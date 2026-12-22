"""Offline gallery behavior and safety checks."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
CLI = ROOT / "scripts" / "figure_gallery.py"


class GalleryTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.base = Path(temp.name) / "refs"
        self.base.mkdir()
        self.data = json.loads((ROOT / "examples/research/gallery.json").read_text("utf-8-sig"))
        self.path = self.base / "refs.json"

    def invoke(self, *args, fail=False, task="poster"):
        before = json.dumps(self.data)
        self.path.write_text(before, encoding="utf-8")
        out = subprocess.run([sys.executable, str(CLI), "refs.json", "paired", task, *args],
                             cwd=self.base, capture_output=True)
        self.assertEqual(self.path.read_text("utf-8"), before)
        self.assertEqual(out.returncode, 2 if fail else 0, out.stderr)
        if not fail:
            return json.loads(out.stdout)

    def test_html_and_selected(self):
        self.data["items"][1]["borrow"] = "<script>alert(0)</script>"
        rows = self.invoke("--query", "DENSE", "--limit", "1", "--html", "index.html",
                           "--bundle", "picked.json")
        self.assertEqual([r["id"] for r in rows], ["B"])
        page = (self.base / "index.html").read_text("utf-8")
        self.assertIn("&lt;script&gt;", page)
        self.assertNotIn("<script>", page)
        self.assertNotIn("https://", page)
        self.assertEqual(json.loads((self.base / "picked.json").read_text())["items"][0]["id"], "A")
        self.invoke("--html", "index.html", fail=True)
        self.assertEqual(page, (self.base / "index.html").read_text("utf-8"))

    def test_preferences(self):
        rows = self.invoke("--set", "task", "A", "clear", "--set", "task", "B", "select",
                           "--set", "global", "A", "reject", "--save", "new.json")
        self.assertEqual([r["id"] for r in rows], ["B"])
        self.data = json.loads((self.base / "new.json").read_text())
        rows = self.invoke(task="thesis")
        self.assertEqual([r["id"] for r in rows], ["B", "C"])
        self.assertEqual(rows[0]["preference"], "like")

    def test_invalid_inputs(self):
        for args in (("--set", "global", "A", "select"), ("--set", "task", "D", "like"),
                     ("--set", "kind", "A", "wrong"), ("--limit", "0")):
            self.invoke(*args, "--save", "bad.json", fail=True)
        self.assertFalse((self.base / "bad.json").exists())
        self.invoke("--set", "task", "A", "select", fail=True)
        self.invoke("--bundle", "empty.json", task="thesis", fail=True)
        self.invoke("--limit", "0", fail=True)

    def test_unsafe_images(self):
        (self.base.parent / "outside.png").write_bytes(b"outside")
        for name in ("../outside.png", "https://example.org/x.png", "test.svg", "file:ref.png"):
            self.data["items"][0]["image"] = name
            self.invoke("--html", "bad.html", fail=True)
        self.assertFalse((self.base / "bad.html").exists())

    def test_local_image(self):
        try:
            from PIL import Image
        except ImportError:
            self.skipTest("Optional Pillow unavailable")
        self.data["items"][0]["image"] = "plot.png"
        Image.new("RGB", (10, 10)).save(self.base / "plot.png")
        self.invoke("--html", "test.html")
        self.assertIn("data:image/png;base64,", (self.base / "test.html").read_text("utf-8"))
