"""Local checks for CSV profiles, claim bindings and figure geometry. Python 3.10+."""
import argparse
import csv
import hashlib
import struct
from statistics import median, quantiles
import json
import zipfile
import re
import sys
from collections import Counter
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP
from pathlib import Path
from xml.etree import ElementTree as ET

from ooxml_audit import load_parts

MISSING = {"", "na", "n/a", "null", "nan"}


def number(value):
    if isinstance(value, bool):
        raise ValueError("Boolean supplied as a number")
    try:
        d = Decimal(str(value))
    except InvalidOperation as exc:
        raise ValueError("Expected a numeric value") from exc
    if not d.is_finite() or abs(d.adjusted()) > 100 or len(d.as_tuple().digits) > 24:
        raise ValueError("Non-finite or unsupported numeric precision")
    return d


def rows(path):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.reader(stream, strict=True)
        head = [k.strip() for k in next(reader, [])]
        if not head or not all(head) or len(head) != len(set(head)):
            raise ValueError("Missing or duplicate column names")
        result = []
        for i, row in enumerate(reader, 2):
            if len(row) != len(head):
                raise ValueError(f"Invalid width at record {i}")
            result.append(dict(zip(head, (v.strip() for v in row))))
    if not result:
        raise ValueError("No observations")
    return result


def profile(path, group=None, pair=None):
    data = rows(path)
    columns = {}
    for k in data[0]:
        values = [r[k] for r in data if r[k].casefold() not in MISSING]
        info = {"missing": len(data) - len(values), "unique": len(set(values))}
        numeric = []
        for v in values:
            try:
                numeric.append(number(v))
            except ValueError:
                continue
        info["numeric_count"] = len(numeric)
        if numeric and len(numeric) == len(values):
            info.update(min=str(min(numeric)), max=str(max(numeric)),
                        nonpositive=sum(x <= 0 for x in numeric))
            info["median"] = str(median(numeric))
            if len(numeric) >= 4:
                q1, _, q3 = quantiles(numeric, n=4, method="inclusive")
                fence = (q3 - q1) * Decimal("1.5")
                info.update(q1=str(q1), q3=str(q3),
                            outside_fences=sum(x < q1-fence or x > q3+fence for x in numeric))
        elif numeric:
            info["mixed_numeric_text"] = True
        columns[k] = info
    report = {"rows": len(data), "columns": columns,
              "repeated_rows": len(data) - len({tuple(r.values()) for r in data})}
    if pair and (not group or pair == group):
        raise ValueError("Pairing needs distinct group and pair columns")
    for key in filter(None, [group, pair]):
        if key not in columns or columns[key]["missing"]:
            raise ValueError("Unknown or incomplete grouping key")
    if group:
        counts = Counter(r[group] for r in data)
        report["group_sizes"] = sorted(counts.values())
        if pair:
            keys = Counter((r[pair], r[group]) for r in data)
            sizes = Counter(subject for subject, _ in keys)
            report["pairing"] = {
                "repeated_cells": sum(n > 1 for n in keys.values()),
                "incomplete_subjects": sum(n != len(counts) for n in sizes.values()),
                "conditions": len(counts)}
    return report


def local(base, name):
    if not isinstance(name, str) or not name or re.match(r"[/\\]|^[a-zA-Z]:|.*://", name):
        raise ValueError("Expected a relative file path")
    path = (base / name).resolve()
    if not path.is_relative_to(base) or not path.is_file():
        raise ValueError("Missing file or path outside manifest directory")
    return path


def paragraphs(path):
    if path.suffix.lower() in {".md", ".txt", ".tex"}:
        return {"text": path.read_text("utf-8-sig").splitlines()}
    if path.suffix.lower() not in {".pptx", ".docx"}:
        raise ValueError("Unsupported target format")
    result = {}
    for name, content in load_parts(path.read_bytes()).items():
        match = re.fullmatch(r"ppt/(slides/slide|notesSlides/notesSlide)(\d+)\.xml", name)
        if name != "word/document.xml" and not match:
            continue
        if b"<!DOCTYPE" in content.upper() or b"<!ENTITY" in content.upper():
            raise ValueError("DTD is not supported")
        key = "body" if not match else ("slide" if match[1].startswith("s") else "notes") + match[2]
        root = ET.fromstring(content)
        result[key] = ["".join(t.text or "" for t in p.iter() if t.tag.endswith("}t"))
                       for p in root.iter() if p.tag.endswith("}p")]
    return result


def binding(base, obj):
    path = local(base, obj["csv"])
    where = obj["where"]
    if not isinstance(where, dict) or not where or not all(isinstance(v, str) for v in where.values()):
        raise ValueError("Use nonempty exact string filters")
    selected = [r for r in rows(path) if all(r[k] == v for k, v in where.items())]
    if len(selected) != 1:
        raise ValueError(f"Expected one source record, found {len(selected)}")
    return number(selected[0][obj["column"]]), hashlib.sha256(path.read_bytes()).hexdigest()


def positive(x):
    value = float(number(x))
    if value <= 0:
        raise ValueError("Dimensions and thresholds must be positive")
    return value


def geometry(fig):
    factor = positive(fig["width_mm"]) / positive(fig["design_mm"])
    size = positive(fig["min_pt"]) * factor
    errors = []
    if size < positive(fig["required_pt"]) - 1e-8:
        errors.append("type below target size")
    out = {"placed_min_pt": round(size, 3)}
    if "pixels" in fig or "required_ppi" in fig:
        ppi = positive(fig["pixels"]) * 25.4 / positive(fig["width_mm"])
        out["effective_ppi"] = round(ppi, 2)
        if ppi < positive(fig["required_ppi"]) - 1e-8:
            errors.append("raster below target resolution")
    return out, errors


def figure_check(base, item):
    fig = dict(item)
    actual = {}
    if "png" in fig:
        data = local(base, fig["png"]).read_bytes()
        if (data[:16] != b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR" or len(data) < 45
                or data[-12:] != b"\0\0\0\0IEND\xaeB\x60\x82"):
            raise ValueError("Expected PNG with IHDR and IEND")
        width, height = struct.unpack(">II", data[16:24])
        if min(width, height) <= 0 or fig.get("pixels", width) != width:
            raise ValueError("PNG dimensions invalid or inconsistent with manifest")
        fig["pixels"] = width
        actual = {"raster_px": [width, height], "sha256": hashlib.sha256(data).hexdigest()}
    report, errors = geometry(fig)
    return {**report, **actual}, errors


def verify(path):
    base = path.resolve().parent
    spec = json.loads(path.read_text("utf-8-sig"))
    if not isinstance(spec, dict) or set(spec) - {"claims", "figures"}:
        raise ValueError("Expected claims or figures")
    result = {"checks": [], "errors": [], "visual_review": "not performed",
              "semantic_review": "not performed"}
    seen = set()
    docs = {}
    for group in ("claims", "figures"):
        items = spec.get(group, [])
        if not isinstance(items, list):
            raise ValueError("Expected an array")
        for item in items:
            if not isinstance(item, dict):
                raise ValueError("Expected an object")
            uid = item["id"]
            if not isinstance(uid, str) or not uid.strip() or uid in seen:
                raise ValueError("Missing or duplicate id")
            seen.add(uid)
            if group == "figures":
                row, errors = figure_check(base, item)
            else:
                value, digest = binding(base, item)
                hashes = [digest]
                if "baseline" in item:
                    baseline, digest = binding(base, item["baseline"])
                    value -= baseline
                    hashes.append(digest)
                places = item["places"]
                if type(places) is not int or not 0 <= places <= 12:
                    raise ValueError("places must be 0 through 12")
                scale = {False: 1, True: 100}
                percent = item.get("times100", False)
                if type(percent) is not bool:
                    raise ValueError("times100 must be boolean")
                value = (value * scale[percent]).quantize(Decimal(1).scaleb(-places), ROUND_HALF_UP)
                expected = format(value, "f")
                errors = []
                targets = item["targets"]
                if not isinstance(targets, list) or not targets:
                    raise ValueError("No target checks")
                for i, target in enumerate(targets, 1):
                    file = local(base, target["file"])
                    if file not in docs:
                        docs[file] = paragraphs(file)
                    pattern = target["pattern"]
                    if not isinstance(pattern, str) or pattern.count("{}") != 1 or len(pattern.strip()) < 3:
                        raise ValueError("Provide one {} with contextual text")
                    before, after = pattern.split("{}")
                    regex = re.escape(before) + r"(?<![\d.,+\-−])" + re.escape(expected) + r"(?!\d|[.,]\d)" + re.escape(after)
                    matches = sum(len(re.findall(regex, line)) for line in docs[file].get(target["part"], []))
                    if before.strip() and after.strip():
                        variant = re.escape(before) + r"[+\-−]?\d+(?:[.,]\d+)*" + re.escape(after)
                        count = sum(len(re.findall(variant, line)) for line in docs[file].get(target["part"], []))
                        if count > matches and matches:
                            errors.append(f"target {i}: conflicting number in the same context")
                    if matches != 1:
                        errors.append(f"target {i}: expected one literal match, got {matches}")
                row = {"expected": expected, "sources_sha256": hashes, "targets": len(targets)}
            result["checks"].append({"id": uid, **row})
            result["errors"].extend(f"{uid}: {e}" for e in errors)
    if not seen:
        raise ValueError("No checks requested")
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(required=True, dest="mode")
    p = sub.add_parser("profile")
    p.add_argument("csv", type=Path)
    p.add_argument("--group")
    p.add_argument("--pair")
    sub.add_parser("verify").add_argument("manifest", type=Path)
    a = parser.parse_args()
    try:
        report = verify(a.manifest) if a.mode == "verify" else profile(a.csv, a.group, a.pair)
    except (OSError, KeyError, ValueError, TypeError, ArithmeticError, csv.Error,
            ET.ParseError, zipfile.BadZipFile, AttributeError, RecursionError) as exc:
        parser.error(str(exc))
    print(json.dumps(report, ensure_ascii=True, indent=2))
    return int(bool(report.get("errors")))


if __name__ == "__main__":
    sys.exit(main())
