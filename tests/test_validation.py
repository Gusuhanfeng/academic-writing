import shutil
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from validate_skill import validate


class ValidationTests(unittest.TestCase):
    def test_cli_supports_non_chinese_output_code_page(self):
        env = dict(os.environ, PYTHONIOENCODING="cp1252")
        result = subprocess.run(
            [sys.executable, str(ROOT / "scripts/validate_skill.py"), str(ROOT)],
            capture_output=True, env=env)
        self.assertEqual(0, result.returncode, result.stderr)
        self.assertIn("通过", result.stdout.decode("utf-8"))

    def test_current_package(self):
        self.assertEqual([], validate(ROOT))

    def test_private_files_are_not_publishable(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "academic-writing"
            shutil.copytree(ROOT, root, ignore=shutil.ignore_patterns(".git", "__pycache__", "dist"))
            (root / "LOCAL.md").write_text("private", encoding="utf-8")
            (root / "private.doc").write_bytes(b"private")
            errors = validate(root)
            self.assertIn("Private workspace file: LOCAL.md", errors)
            self.assertIn("Excluded publication artifact: private.doc", errors)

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
