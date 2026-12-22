import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from zipfile import ZipFile

SCRIPTS = Path(__file__).resolve().parents[1] / "scripts"
sys.path.insert(0, str(SCRIPTS))
from revision_check import compare, markers


class RevisionReview(unittest.TestCase):
    def review(self, a, b):
        return compare({"text": [a]}, {"text": [b]})["review"]

    def test_chinese(self):
        rows = self.review("未显著提高 2.4 个百分点[1–3]。", "下降 2.4%[1]。")
        self.assertEqual({r["category"] for r in rows},
                         {"quantity", "negation", "qualification", "direction", "citation"})

    def test_english(self):
        rows = self.review(r"May not increase by 3 ms \cite{First}",
                           r"Decreased by 3 s \cite{Second}")
        self.assertEqual(len(rows), 5)

    def test_unit_and_sign(self):
        self.assertFalse(self.review("升高 ２％。", r"升高 2\%。"))
        self.assertFalse(self.review("−2.1e-3 kg", "-2.1e-3kg"))
        self.assertTrue(self.review("p<0.01", "p>0.01"))
        self.assertTrue(self.review("2 MHz", "2 Hz"))
        self.assertEqual(markers("12 [3, 4]")["quantity"], ["12"])

    def test_order_and_repetition(self):
        self.assertTrue(self.review("A 12 B 13", "A 13 B 12"))
        self.assertTrue(self.review("A 12 B 12", "A 12"))
        self.assertFalse(self.review("The sample contained 12 patients.", "We enrolled 12 patients."))

    def test_location_and_privacy(self):
        result = compare({"slide1": ["old", "Private name 8"]}, {"slide1": ["old", "9"]})
        self.assertNotIn("Private", str(result))
        self.assertEqual(result["review"][0]["before"], [{"paragraph": 2, "values": ["8"]}])
        self.assertEqual(result["semantic_equivalence"], "not assessed")

    def test_part_moves(self):
        result = compare({"slide1": ["2 kg"]}, {"notes1": ["2 kg"]})
        self.assertEqual(len(result["review"]), 2)

    def test_cli(self):
        with tempfile.TemporaryDirectory() as tmp:
            a, b = (Path(tmp) / name for name in ("a.docx", "b.docx"))
            for path, value in ((a, 2), (b, 5)):
                with ZipFile(path, "w") as z:
                    z.writestr("word/document.xml", f'<p xmlns="urn:test"><t>{value}</t><t>%</t></p>')
            def run(path):
                return subprocess.run([sys.executable, str(SCRIPTS / "revision_check.py"), str(a), str(path)],
                                      capture_output=True)
            self.assertEqual(run(a).returncode, 0)
            result = run(b)
            self.assertEqual(result.returncode, 1)
            self.assertEqual(json.loads(result.stdout)["review"][0]["part"], "body")
            b.write_bytes(b"")
            self.assertEqual(run(b).returncode, 2)

    def test_unreadable(self):
        with self.assertRaises(ValueError):
            compare({"text": [""]}, {"text": ["new"]})
