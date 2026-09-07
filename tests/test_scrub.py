"""Synthetic OOXML fixtures; no private documents or third-party templates."""

import hashlib
import os
import subprocess
import sys
import tempfile
import unittest
import warnings
import zipfile
from pathlib import Path
from unittest.mock import patch
from xml.etree import ElementTree as ET

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import scrub_ooxml_metadata as tool


class ScrubTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)

    def make_package(self, suffix=".docx", extras=None):
        source = self.root / ("测试原稿" + suffix)
        main = "word/document.xml" if suffix == ".docx" else "ppt/presentation.xml"
        parts = {
            main: b"<document>Original author edits</document>",
            "[Content_Types].xml": f'<Types xmlns="{tool.CT}"><Override PartName="/docProps/custom.xml" ContentType="custom"/><Override PartName="/{main}" ContentType="main"/></Types>'.encode(),
            "_rels/.rels": f'<Relationships xmlns="{tool.REL}"><Relationship Id="r1" Type="custom" Target="docProps/custom.xml"/><Relationship Id="r2" Type="main" Target="{main}"/><Relationship Id="r3" Type="link" TargetMode="External" Target="https://example.org/"/></Relationships>'.encode(),
            "docProps/core.xml": f'<cp:coreProperties xmlns:cp="{tool.CP}" xmlns:dc="{tool.DC}"><dc:creator>Fixture Person</dc:creator><dc:title>Private fixture title</dc:title></cp:coreProperties>'.encode(),
            "docProps/app.xml": f'<Properties xmlns="{tool.EP}"><Company>Fixture Company</Company><Slides>1</Slides></Properties>'.encode(),
            "docProps/custom.xml": b"<Properties>private fixture</Properties>",
            "word/comments.xml": b"<comments>Preserved review</comments>",
            "ppt/slides/slide1.xml": b"<spTree><graphicFrame>Visible chart</graphicFrame></spTree>",
            "ppt/notesSlides/notesSlide1.xml": b"<notes>Preserved script</notes>",
            "ppt/embeddings/data.xlsx": b"preserved-embedded-fixture",
        }
        parts.update(extras or {})
        with zipfile.ZipFile(source, "w") as z:
            for name, data in parts.items():
                z.writestr(name, data)
        return source

    def test_both_formats_preserve_content_and_input(self):
        for suffix in (".docx", ".pptx"):
            with self.subTest(suffix=suffix):
                source = self.make_package(suffix)
                digest = hashlib.sha256(source.read_bytes()).hexdigest()
                output = self.root / ("新副本" + suffix)
                report = tool.scrub(source, output, "公开标题")
                self.assertFalse(report["content_anonymized"])
                self.assertEqual(digest, hashlib.sha256(source.read_bytes()).hexdigest())
                with zipfile.ZipFile(source) as a, zipfile.ZipFile(output) as b:
                    self.assertNotIn(tool.CUSTOM, b.namelist())
                    for name in a.namelist():
                        if name not in report["changed_parts"] + report["removed_parts"]:
                            self.assertEqual(a.read(name), b.read(name), name)
                    core = ET.fromstring(b.read("docProps/core.xml"))
                    self.assertIsNone(core.find(f"{{{tool.DC}}}creator"))
                    self.assertEqual("公开标题", core.find(f"{{{tool.DC}}}title").text)
                    rels = ET.fromstring(b.read("_rels/.rels"))
                    self.assertEqual(["r2", "r3"], [x.get("Id") for x in rels])
                    ct = ET.fromstring(b.read("[Content_Types].xml"))
                    self.assertFalse(any(x.get("PartName") == "/docProps/custom.xml" for x in ct))

    def test_reject_existing_output_and_same_input(self):
        source = self.make_package()
        original = source.read_bytes()
        for output in (source, self.root / "existing.docx"):
            if output != source:
                output.write_bytes(b"keep me")
            before = output.read_bytes()
            with self.assertRaises(FileExistsError):
                tool.scrub(source, output)
            self.assertEqual(before, output.read_bytes())
        self.assertEqual(original, source.read_bytes())

    def test_invalid_zip_has_no_output(self):
        source = self.root / "bad.docx"
        source.write_bytes(b"not a zip")
        output = self.root / "out.docx"
        with self.assertRaises(zipfile.BadZipFile):
            tool.scrub(source, output)
        self.assertFalse(output.exists())

    def test_invalid_xml_has_no_output(self):
        source = self.make_package(extras={"docProps/core.xml": b"<broken"})
        with self.assertRaises(ET.ParseError):
            tool.scrub(source, self.root / "out.docx")
        self.assertFalse((self.root / "out.docx").exists())

    def test_path_traversal_rejected(self):
        source = self.make_package(extras={"../outside.xml": b"bad"})
        with self.assertRaisesRegex(ValueError, "Unsafe"):
            tool.scrub(source, self.root / "out.docx")

    def test_duplicate_member_rejected(self):
        source = self.make_package()
        with warnings.catch_warnings():
            warnings.simplefilter("ignore", UserWarning)
            with zipfile.ZipFile(source, "a") as z:
                z.writestr("word/document.xml", b"duplicate")
        with self.assertRaisesRegex(ValueError, "Duplicate"):
            tool.scrub(source, self.root / "out.docx")

    def test_signed_document_rejected(self):
        source = self.make_package(extras={"_xmlsignatures/sig1.xml": b"signature"})
        with self.assertRaisesRegex(ValueError, "Signed"):
            tool.scrub(source, self.root / "out.docx")

    def test_size_limits(self):
        source = self.make_package()
        with patch.object(tool, "MAX_BYTES", 1):
            with self.assertRaises(ValueError):
                tool.scrub(source, self.root / "out.docx")
        with patch.object(tool, "MAX_PARTS", 1):
            with self.assertRaises(ValueError):
                tool.scrub(source, self.root / "out.docx")

    def test_mismatched_extension(self):
        with self.assertRaises(ValueError):
            tool.scrub(self.make_package(), self.root / "out.pptx")

    def test_cli_exit_codes(self):
        source = self.make_package()
        output = self.root / "cli.docx"
        command = [sys.executable, str(Path(tool.__file__)), str(source), str(output)]
        self.assertEqual(0, subprocess.run(command, capture_output=True).returncode)
        self.assertNotEqual(0, subprocess.run(command, capture_output=True).returncode)

    def test_cli_errors_support_non_chinese_output_code_page(self):
        source = self.make_package()
        env = dict(os.environ, PYTHONIOENCODING="cp1252")
        command = [sys.executable, str(Path(tool.__file__)), str(source), str(source)]
        result = subprocess.run(command, capture_output=True, env=env)
        self.assertEqual(1, result.returncode)
        self.assertIn("输出必须是新文件", result.stderr.decode("utf-8"))


if __name__ == "__main__":
    unittest.main()
