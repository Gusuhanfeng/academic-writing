import json
from pathlib import Path
import shutil
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from study_plan import inspect


class StudyPlanTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name) / "case"
        shutil.copytree(ROOT / "examples/research", self.root)
        self.path = self.root / "study.json"
        self.plan = json.loads(self.path.read_text("utf-8"))

    def run_plan(self):
        self.path.write_text(json.dumps(self.plan), encoding="utf-8")
        return inspect(self.path)

    def test_portable_handoff(self):
        csv = self.root / "results.csv"
        csv.write_bytes(csv.read_text("utf-8").replace("\n", "\r\n").encode())
        result = self.run_plan()
        self.assertEqual(result["remaining"], 2)
        self.assertEqual(result["sections"]["Future work"][0]["status"], "hypothesis")
        self.assertEqual(result["sections"]["Talk"], result["sections"]["Results"])

    def test_unfinished_claim(self):
        self.plan["claims"][1]["status"] = "observed"
        self.assertFalse(self.run_plan()["sections"])

    def test_failed_and_running_charge_budget(self):
        run = self.plan["runs"][1]
        run.update(status="failed", reason="interrupted")
        self.plan["runs"].append(dict(run, id="retry", status="running"))
        result = self.run_plan()
        self.assertEqual(result["remaining"], 0)
        self.assertEqual(result["active"], ["retry"])
        self.assertEqual(result["failures"][0]["reason"], "interrupted")
        self.plan["budget"] = 2
        self.assertIn("Budget exceeded", self.run_plan()["errors"])

    def test_budget_stop(self):
        self.plan["budget"] = 1
        self.assertEqual(self.run_plan()["next"], "stop at budget")

    def test_changed_evidence(self):
        csv = self.root / "results.csv"
        csv.write_text(csv.read_text().replace("0.745", "0.746"), encoding="utf-8")
        result = self.run_plan()
        self.assertIn("comparison: output changed", result["errors"])
        self.assertGreater(len(result["errors"]), 1)
        self.assertFalse(result["sections"])

    def test_duplicate_and_orphan_ids(self):
        self.plan["runs"][1]["id"] = "comparison"
        with self.assertRaises(ValueError):
            self.run_plan()
        self.plan["runs"][1]["id"] = "orphan"
        with self.assertRaises(ValueError):
            self.run_plan()

    def test_review_counts(self):
        self.plan["screening"] = dict(retrieved=10, duplicates=1, screened_out=2,
                                      unavailable=1, excluded={"scope": 2},
                                      included_reports=4, studies=5)
        self.assertFalse(self.run_plan()["errors"])
        self.plan["screening"]["unavailable"] = 0
        self.assertTrue(self.run_plan()["errors"])
