param([Parameter(Mandatory=$true)][string]$InputFile,[Parameter(Mandatory=$true)][string]$OutputDirectory)
$ErrorActionPreference = 'Stop'
$source = (Resolve-Path -LiteralPath $InputFile).Path
$destination = [IO.Path]::GetFullPath($OutputDirectory)
if (Test-Path -LiteralPath $destination) { throw 'Use a fresh output directory.' }
$extension = [IO.Path]::GetExtension($source).ToLowerInvariant()
if ($extension -notin @('.docx','.pptx')) { throw 'Only DOCX and PPTX are supported.' }
New-Item -ItemType Directory -Path $destination | Out-Null
$application = $null
$document = $null
$count = 0
$overflow = @()
try {
    if ($extension -eq '.pptx') {
        $application = New-Object -ComObject PowerPoint.Application
        $document = $application.Presentations.Open($source,$true,$false,$false)
        foreach ($slide in $document.Slides) {
            $slide.Export((Join-Path $destination ('slide-{0:D2}.png' -f $slide.SlideIndex)),'PNG',1600,[int](1600 * $document.PageSetup.SlideHeight / $document.PageSetup.SlideWidth))
            foreach ($shape in $slide.Shapes) {
                if ($shape.HasTextFrame -and $shape.TextFrame.HasText) {
                    $range = $shape.TextFrame2.TextRange
                    if ($range.BoundHeight -gt $shape.Height + 2 -or $range.BoundWidth -gt $shape.Width + 2) {
                        $overflow += [pscustomobject]@{slide=$slide.SlideIndex;shape=$shape.Id;height=$shape.Height;boundHeight=$range.BoundHeight;width=$shape.Width;boundWidth=$range.BoundWidth}
                    }
                }
            }
        }
        $count = $document.Slides.Count
    } else {
        Add-Type -AssemblyName System.Drawing
        $application = New-Object -ComObject Word.Application
        $document = $application.Documents.Open($source,$false,$true,$false)
        $document.ActiveWindow.View.Type = 3
        $document.Repaginate()
        $pages = $document.ActiveWindow.Panes.Item(1).Pages
        $count = $pages.Count
        for ($i=1; $i -le $count; $i++) {
            [byte[]]$bytes = $pages.Item($i).EnhMetaFileBits
            $stream = New-Object IO.MemoryStream(,$bytes)
            $metafile = $null
            $bitmap = $null
            try {
                $metafile = [Drawing.Imaging.Metafile]::new($stream)
                $targetWidth = 1600
                $targetHeight = [Math]::Max(1,[int][Math]::Round($targetWidth * $metafile.Height / $metafile.Width))
                if ($targetHeight -gt 12000) { throw 'Unexpected page aspect ratio; inspect document manually.' }
                $bitmap = [Drawing.Bitmap]::new($targetWidth,$targetHeight)
                $graphics = [Drawing.Graphics]::FromImage($bitmap)
                try { $graphics.Clear([Drawing.Color]::White); $graphics.DrawImage($metafile,0,0,$bitmap.Width,$bitmap.Height) } finally { $graphics.Dispose() }
                $bitmap.Save((Join-Path $destination ('page-{0:D2}.png' -f $i)),[Drawing.Imaging.ImageFormat]::Png)
            } finally { if($bitmap){$bitmap.Dispose()}; if($metafile){$metafile.Dispose()}; $stream.Dispose() }
        }
    }
    [pscustomobject]@{renderer='Microsoft Office';pages_or_slides=$count;text_boundary_warnings=$overflow;visual_review='NOT_PERFORMED';input_saved=$false;fields_updated=$false} | ConvertTo-Json -Depth 5 | Set-Content -LiteralPath (Join-Path $destination 'render-audit.json') -Encoding utf8
    Write-Output ('Rendered '+$count+' pages/slides; inspect PNGs before claiming visual approval.')
} finally {
    if ($document) { if($extension -eq '.pptx'){$document.Close()}else{$document.Close(0)} }
    if ($application) {
        $remaining = if($extension -eq '.pptx'){$application.Presentations.Count}else{$application.Documents.Count}
        if($remaining -eq 0){$application.Quit()}
    }
}
