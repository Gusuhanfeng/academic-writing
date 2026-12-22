import importlib.util
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from data_plot import prepare
from research_check import profile, verify


class PlotTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name) / "study"
        shutil.copytree(ROOT / "examples/research", self.root)
        self.csv = self.root / "values.csv"
        self.csv.write_text("x,y\n3,2\n2,1\n1,2\n4,100\n", encoding="utf-8")

    def test_profile_and_order(self):
        y = profile(self.csv)["columns"]["y"]
        self.assertEqual(y["outside_fences"], 1)
        self.assertEqual(float(y["median"]), 2)
        self.assertEqual(prepare(self.csv, "line", "x", "y")[0], (1, 2))
        self.assertEqual(len(prepare(self.csv, "ecdf", "y", None)), 4)
        with self.assertRaises(ValueError):
            prepare(self.csv, "line", "y", "x")

    def test_no_silent_drop(self):
        self.csv.write_text("x,y\nA,1\nB,NA\n", encoding="utf-8")
        with self.assertRaises(ValueError):
            prepare(self.csv, "strip", "x", "y")

    def test_conflicting_claim(self):
        text = self.root / "talk.md"
        line = text.read_text(encoding="utf-8")
        text.write_text(line + line.replace("2.4", "1.7"), encoding="utf-8")
        self.assertIn("conflicting", verify(self.root / "check.json")["errors"][0])

    @unittest.skipUnless(importlib.util.find_spec("matplotlib"), "Optional Matplotlib unavailable")
    def test_export_and_dimensions(self):
        for kind in ("ecdf", "line", "scatter", "strip", "paired"):
            out = self.root / kind
            args = ["data_plot.py", kind, self.csv, out, "--x", "x"]
            if kind == "paired":
                args = ["paired_plot.py", self.root / "pairs.csv", out,
                        "--group", "condition", "--pair", "subject", "--value", "score",
                        "--before", "A", "--after", "B", "--ylabel", "Score"]
            elif kind != "ecdf":
                args.extend(["--y", "y"])
            subprocess.run([sys.executable, *args], cwd=ROOT / "scripts", check=True)
            for ext in ("png", "pdf", "svg"):
                self.assertGreater((out / (kind + "." + ext)).stat().st_size, 100)
            fig = json.loads((out / "summary.json").read_text("utf-8"))
            fig.update(id=kind, width_mm=85, required_pt=8, required_ppi=300)
            manifest = out / "qa.json"
            self.assertTrue(manifest.is_file())
            report = verify(manifest)
            self.assertFalse(report["errors"])
            self.assertAlmostEqual(report["checks"][0]["effective_ppi"], 360, delta=1)
            fig["pixels"] = 1
            manifest.write_text(json.dumps({"figures":[fig]}), encoding="utf-8")
            with self.assertRaises(ValueError):
                verify(manifest)
