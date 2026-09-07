import shutil
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from validate_skill import validate


class ValidationTests(unittest.TestCase):
    def test_current_package(self):
        self.assertEqual([], validate(ROOT))

    def test_missing_translation_and_broken_link(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "academic-writing"
            shutil.copytree(ROOT, root, ignore=shutil.ignore_patterns(".git", "__pycache__", "dist"))
            (root / "references/zh/quality-contract.md").unlink()
            errors = validate(root)
            self.assertTrue(any("Reference pairs differ" in e for e in errors))
            self.assertTrue(any("Broken/escaping link" in e for e in errors))


if __name__ == "__main__":
    unittest.main()
