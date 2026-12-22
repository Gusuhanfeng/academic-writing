import json
from pathlib import Path
import shutil
import sys
import tempfile
import unittest
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import research_check as rc
from figure_gallery import rank
from paired_plot import paired
from ooxml_audit import audit_bytes


class ResearchChecks(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.dir = Path(tmp.name) / "case"
        shutil.copytree(ROOT / "examples/research", self.dir)
        self.path = self.dir / "check.json"
        self.spec = json.loads(self.path.read_text("utf-8"))
        self.data = self.dir / "pairs.csv"

    def check(self):
        self.path.write_text(json.dumps(self.spec), encoding="utf-8")
        return rc.verify(self.path)

    def test_example(self):
        result = self.check()
        self.assertFalse(result["errors"])
        self.assertEqual(result["checks"][0]["expected"], "2.4")
        self.assertEqual(result["checks"][1]["placed_min_pt"], 8)

    def test_stale_and_repeated(self):
        path = self.dir / "talk.md"
        line = path.read_text("utf-8")
        for text in (line * 2, line.replace("2.4", "12.4"), line.replace("2.4", "2.41")):
            path.write_text(text, encoding="utf-8")
            self.assertEqual(len(self.check()["errors"]), 1)

    def test_dimensions(self):
        self.spec["figures"][0].update(min_pt=12, pixels=200)
        self.assertEqual(len(self.check()["errors"]), 2)

    def test_missing_or_duplicate_row(self):
        c = self.spec["claims"][0]
        for where in ({"model":"unknown"}, {"split":"validation"}):
            c["where"] = where
            with self.assertRaises(ValueError):
                self.check()

    def test_paths(self):
        (self.dir.parent / "outside.csv").write_text("model,accuracy", encoding="utf-8")
        with self.assertRaises(ValueError):
            rc.local(self.dir, "../outside.csv")

    def test_pairs(self):
        def read():
            return paired(self.data, "subject", "condition", "score", "A", "B")
        self.assertEqual(sum(y-x for x,y in read()), 8)
        with self.data.open("a", encoding="utf-8") as f:
            f.write("1,A,91\n5,B,79\n")
        info = rc.profile(self.data, "condition", "subject")["pairing"]
        self.assertEqual((info["incomplete_subjects"], info["repeated_cells"]), (1, 1))
        with self.assertRaises(ValueError):
            read()

    def test_bad_csv(self):
        for text in ("a,a\n1,2", "a,b\n1", "a,b\n"):
            self.data.write_text(text, encoding="utf-8")
            with self.assertRaises(ValueError):
                rc.profile(self.data)

    def test_scopes(self):
        gallery = json.loads((self.dir / "gallery.json").read_text("utf-8"))
        def ids(task):
            return [r["id"] for r in rank(gallery, "paired", task, ["dense"])]
        self.assertEqual(ids("poster"), ["A", "B"])
        self.assertEqual(ids("paper"), ["B", "C", "A"])

    def test_office_runs(self):
        for name, part, key in (("paper.docx","word/document.xml","body"),
                                ("talk.pptx","ppt/slides/slide3.xml","slide3"),
                                ("talk.pptx","ppt/notesSlides/notesSlide5.xml","notes5")):
            with ZipFile(self.dir / name, "w") as z:
                z.writestr(part, '<p xmlns="urn:test"><t>2.</t><t>4 pp</t></p>')
            self.spec["claims"][0]["targets"] = [{"file":name,"part":key,"pattern":"{} pp"}]
            self.assertFalse(self.check()["errors"])
            with self.assertRaises(ValueError):
                audit_bytes((self.dir / name).read_bytes())

    def test_no_empty_check(self):
        self.spec = {}
        with self.assertRaises(ValueError):
            self.check()
