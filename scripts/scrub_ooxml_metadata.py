#!/usr/bin/env python3
"""Write a properties-cleaned DOCX/PPTX copy; never overwrite or anonymize content."""

from __future__ import annotations

import argparse
import copy
import io
import json
import posixpath
import sys
import zipfile
from pathlib import Path, PurePosixPath
from xml.etree import ElementTree as ET

CP = "http://schemas.openxmlformats.org/package/2006/metadata/core-properties"
DC = "http://purl.org/dc/elements/1.1/"
DT = "http://purl.org/dc/terms/"
EP = "http://schemas.openxmlformats.org/officeDocument/2006/extended-properties"
REL = "http://schemas.openxmlformats.org/package/2006/relationships"
CT = "http://schemas.openxmlformats.org/package/2006/content-types"
MAX_BYTES = 128 * 1024 * 1024
MAX_PARTS = 10000
CUSTOM = "docProps/custom.xml"


def serialize(root: ET.Element) -> bytes:
    return ET.tostring(root, encoding="utf-8", xml_declaration=True)


def scrub(source: Path, output: Path, title: str | None = None) -> dict:
    source, output = Path(source), Path(output)
    suffix = source.suffix.lower()
    if suffix not in {".docx", ".pptx"} or output.suffix.lower() != suffix:
        raise ValueError("Use matching .docx or .pptx extensions / 输入输出扩展名须一致")
    if source.resolve() == output.resolve() or output.exists():
        raise FileExistsError("Output must be a new file / 输出必须是新文件")
    if source.stat().st_size > MAX_BYTES:
        raise ValueError("Package exceeds size limit / 文件超出大小限制")
    changed: list[str] = []
    removed: list[str] = []
    buffer = io.BytesIO()
    with zipfile.ZipFile(source) as zin:
        infos = zin.infolist()
        names = [item.filename for item in infos]
        if len(infos) > MAX_PARTS or sum(i.file_size for i in infos) > MAX_BYTES:
            raise ValueError("Expanded package exceeds limits / 解压大小或部件数超限")
        if len(set(names)) != len(names):
            raise ValueError("Duplicate ZIP member / ZIP 部件名称重复")
        for name in names:
            p = PurePosixPath(name)
            if p.is_absolute() or ".." in p.parts or "\\" in name or ":" in name:
                raise ValueError("Unsafe ZIP member path / ZIP 路径异常")
        main_part = "word/document.xml" if suffix == ".docx" else "ppt/presentation.xml"
        if not {"[Content_Types].xml", "_rels/.rels", main_part}.issubset(names):
            raise ValueError("Not a supported OOXML package / 不是受支持的 OOXML 包")
        if any(n.startswith("_xmlsignatures/") for n in names):
            raise ValueError("Signed documents must not be rewritten / 不改写数字签名文档")
        if zin.testzip() is not None:
            raise ValueError("Corrupt ZIP member / ZIP 数据损坏")
        with zipfile.ZipFile(buffer, "w", compression=zipfile.ZIP_DEFLATED) as zout:
            for item in infos:
                name = item.filename
                data = original = zin.read(name)
                if name == CUSTOM:
                    removed.append(name)
                    continue
                if name in {"docProps/core.xml", "docProps/app.xml"}:
                    root = ET.fromstring(data)
                    if name.endswith("core.xml"):
                        fields = {(DC, "creator"), (CP, "lastModifiedBy"),
                                  (CP, "lastPrinted"), (CP, "revision"),
                                  (DT, "created"), (DT, "modified"),
                                  (DC, "title"), (DC, "subject"),
                                  (DC, "description"), (CP, "keywords"),
                                  (CP, "category"), (CP, "contentStatus"), (DC, "identifier")}
                        for ns, field in fields:
                            for child in root.findall(f"{{{ns}}}{field}"):
                                root.remove(child)
                        if title is not None:
                            ET.SubElement(root, f"{{{DC}}}title").text = title
                    else:
                        for field in ("Company", "Manager", "HyperlinkBase", "Template"):
                            for child in root.findall(f"{{{EP}}}{field}"):
                                root.remove(child)
                    data = serialize(root)
                elif name == "[Content_Types].xml":
                    root = ET.fromstring(data)
                    for child in list(root):
                        if child.tag == f"{{{CT}}}Override" and child.get("PartName") == "/" + CUSTOM:
                            root.remove(child)
                    data = serialize(root)
                elif name == "_rels/.rels":
                    root = ET.fromstring(data)
                    for child in list(root):
                        if (child.tag == f"{{{REL}}}Relationship"
                                and child.get("TargetMode") != "External"
                                and posixpath.normpath(child.get("Target", "").lstrip("/")) == CUSTOM):
                            root.remove(child)
                    data = serialize(root)
                if data != original:
                    changed.append(name)
                entry = copy.copy(item)
                entry.comment = b""
                entry.extra = b""
                entry.date_time = (2000, 1, 1, 0, 0, 0)
                zout.writestr(entry, data)
    # Validate before exclusive creation so malformed input cannot destroy output.
    with output.open("xb") as handle:
        try:
            handle.write(buffer.getvalue())
        except BaseException:
            handle.close()
            output.unlink(missing_ok=True)
            raise
    return {"changed_parts": changed, "removed_parts": removed,
            "content_anonymized": False, "visual_review_performed": False}


def main() -> None:
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8", errors="backslashreplace")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--title", help="Optional replacement title / 可选新标题")
    args = parser.parse_args()
    try:
        report = scrub(args.source, args.output, args.title)
    except (OSError, ValueError, zipfile.BadZipFile, ET.ParseError) as exc:
        parser.exit(1, f"Failed / 失败: {exc}\n")
    print(json.dumps(report, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
