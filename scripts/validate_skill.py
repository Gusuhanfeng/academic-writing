#!/usr/bin/env python3
"""Check public package structure and links, not scientific correctness."""

import json
import hashlib
import re
import sys
from pathlib import Path
from urllib.parse import unquote

REQUIRED = ("SKILL.md", "SKILL.en.md", "README.md", "README.en.md",
            "agents/openai.yaml", "LICENSE", "NOTICE.md")
TEXT_SUFFIXES = {".md", ".py", ".yaml", ".yml", ".json", ".ps1", ".tex", ".csv"}
REVIEWED_TEMPLATES = {
    "templates/master-thesis.docx": "6f54895f011287bdc06cf13e7f1569c3ff57030f28a845be0bdc4bad58e4f51b",
    "templates/midterm-report.docx": "32e5542d755cbac34c5a9f41ede0602c084283ca791761a77df99bcef3c72a38",
    "templates/opening-defense.pptx": "fe4c79e50f8aac95262af2a2a4b6853ba8674160892975944414401cb3510469",
    "templates/opening-report.docx": "2803387691aaa823500b667d347203e22dcd1a5fc530cad30667a16877f51575",
}


def validate(root: Path) -> list[str]:
    root = root.resolve()
    errors = []
    for name in REQUIRED:
        if not (root / name).is_file():
            errors.append(f"Missing: {name}")
    skill = root / "SKILL.md"
    if skill.exists():
        text = skill.read_text(encoding="utf-8")
        match = re.match(r"\A---\n(.*?)\n---\n", text, re.S)
        if not match or not re.search(r"^name: academic-writing$", match[1], re.M):
            errors.append("Invalid skill name/frontmatter")
        if not match or not re.search(r"^description: .+", match[1], re.M):
            errors.append("Missing skill description")
    en = {p.name for p in (root / "references").glob("*.md")}
    zh = {p.name for p in (root / "references/zh").glob("*.md")}
    if not en or en != zh:
        errors.append(f"Reference pairs differ: {sorted(en ^ zh)}")
    files = [p for p in root.rglob("*") if p.is_file()
             and not any(x in {".git", "__pycache__", ".venv", "dist"} for x in p.relative_to(root).parts)]
    for file in files:
        relative = file.relative_to(root).as_posix()
        if file.name == "LOCAL.md" or relative.startswith(("local-inputs/", "outputs/")):
            errors.append(f"Private workspace file: {relative}")
        if file.suffix.lower() in {".doc", ".ppt", ".docx", ".pptx", ".pdf", ".pyc", ".docm", ".pptm"}:
            if relative not in REVIEWED_TEMPLATES or hashlib.sha256(file.read_bytes()).hexdigest() != REVIEWED_TEMPLATES[relative]:
                errors.append(f"Excluded publication artifact: {relative}")
        if file.suffix not in TEXT_SUFFIXES:
            continue
        try:
            text = file.read_text(encoding="utf-8")
        except UnicodeError:
            errors.append(f"Not UTF-8: {relative}")
            continue
        if "\ufffd" in text:
            errors.append(f"Replacement character: {relative}")
        # Flag concrete user-machine paths and common credential formats.
        if re.search(r"(?i)\b[a-z]:[\\/]|/(?:Users|home)/[a-zA-Z0-9_-]+/", text):
            errors.append(f"Personal machine path: {relative}")
        if re.search(r"(?:gh[pousr]_[A-Za-z0-9]{20,}|sk-[A-Za-z0-9_-]{24,}|-----BEGIN [A-Z ]*PRIVATE KEY-----)", text):
            errors.append(f"Potential credential: {relative}")
        if file.suffix == ".json":
            try:
                json.loads(text)
            except ValueError:
                errors.append(f"Invalid JSON: {relative}")
        if file.suffix == ".md":
            for target in re.findall(r"\[[^\]]*\]\(([^\s)]+)\)", text):
                if re.match(r"[a-zA-Z][a-zA-Z0-9+.-]*:", target) or target.startswith("#"):
                    continue
                path = (file.parent / unquote(target.split("#")[0])).resolve()
                if not path.is_relative_to(root) or not path.exists():
                    errors.append(f"Broken/escaping link in {relative}: {target}")
    return errors


if __name__ == "__main__":
    # Redirected Windows output may default to a non-Chinese code page.
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8", errors="backslashreplace")
    problems = validate(Path(sys.argv[1] if len(sys.argv) > 1 else "."))
    for problem in problems:
        print(problem)
    print(f"{'FAIL / 失败' if problems else 'PASS / 通过'}: package checks; not behavioral or visual QA")
    sys.exit(bool(problems))
