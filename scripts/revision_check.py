"""Read-only review prompts for changed facts in two versions of a manuscript."""
import argparse
import json
import re
import unicodedata
from difflib import SequenceMatcher
from pathlib import Path
from xml.etree import ElementTree
from zipfile import BadZipFile

from research_check import paragraphs


# Compare surface forms only. Do not infer equivalence or translate units.
PATTERNS = {
    "citation": r"\[\s*\d+(?:\s*[,;–-]\s*\d+)*\s*\]|\\(?:cite[pt]?|[a-z]+cite)\*?(?:\[[^\]]*\])*\{[^}]+\}",
    "quantity": (
        r"(?:(?:[<>]=?|[≤≥≈=])\s*)?[+−-]?(?:(?:\d{1,3}(?:,\d{3})+|\d+)(?:\.\d+)?|\.\d+)(?:[eE][+-]?\d+)?"
        r"(?:\s*(?:\\?%|‰|个百分点|人次|样本|例|人|组|秒|分钟|小时|毫秒|天|年|次|"
        r"(?i:percentage\s+points?|percent|seconds?|minutes?|hours?|days?|years?|subjects?|patients?|samples?)"
        r"(?![a-zA-Z])|(?:m/s|km/h|kg|mg|μg|g|ms|ns|μs|s|min|h|mm|cm|km|m|mL|L|Hz|kHz|MHz|GHz|MB|GB|°C|K|dB)"
        r"(?![a-zA-Z])))?"
    ),
    "negation": r"并非|没有|未|不|无|否认|缺乏|(?i:(?:\b)(?:no|not|never|without|neither|nor|none)\b|n['’]t\b)",
    "direction": (
        r"增加|增长|上升|提升|升高|提高|高于|大于|优于|降低|减少|下降|低于|小于|劣于|[↑↓]|"
        r"(?i:(?:\b)(?:(?:increas|decreas|improv|reduc)(?:e[sd]?|ing)|fell|rose|higher|lower|better|worse|more|less)\b)"
    ),
    "qualification": (
        r"可能|显著|相关|导致|证明|表明|仅|所有|"
        r"(?i:(?:\b)(?:may|might|could|only|all|significant(?:ly)?|associated|caus(?:e[ds]?|al)|prove[ds]?)\b)"
    ),
}
# Keep units and citations attached to values. Avoid swallowing inter-word spaces.
MARKER = re.compile("|".join(f"(?P<{k}>{v})" for k, v in PATTERNS.items()))


def markers(line):
    result = {}
    for match in MARKER.finditer(unicodedata.normalize("NFKC", line)):
        category = match.lastgroup
        value = match.group().strip()
        if category == "quantity":
            value = "".join(value.split()).replace("−", "-").replace("\\%", "%")
        elif category != "citation":
            value = value.lower()
        result.setdefault(category, []).append(value)
    return result


def compare(before, after):
    if not all(any(line.strip() for lines in d.values() for line in lines)
               for d in (before, after)):
        raise ValueError("No readable paragraphs in one or both inputs")
    findings = []
    for part in sorted(before.keys() | after.keys()):
        left, right = before.get(part, []), after.get(part, [])
        # Exact unchanged paragraphs anchor edits. Compare changed blocks in order
        # and retain one-based locations even when paragraphs split or merge.
        for op, i, j, k, n in SequenceMatcher(None, left, right, autojunk=False).get_opcodes():
            if op == "equal":
                continue
            a = [markers(x) for x in left[i:j]]
            b = [markers(x) for x in right[k:n]]
            for category in PATTERNS:
                old = [{"paragraph": i + t + 1, "values": r[category]}
                       for t, r in enumerate(a) if category in r]
                new = [{"paragraph": k + t + 1, "values": r[category]}
                       for t, r in enumerate(b) if category in r]
                if [r["values"] for r in old] != [r["values"] for r in new]:
                    findings.append({"part": part, "category": category, "before": old, "after": new})
    return {"review": findings, "semantic_equivalence": "not assessed",
            "scope": "Selected surface markers in extracted paragraphs. Inspect context manually."}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("before", type=Path)
    parser.add_argument("after", type=Path)
    args = parser.parse_args()
    try:
        groups = ["text" if f.suffix.lower() in (".md", ".txt", ".tex") else f.suffix.lower()
                  for f in (args.before, args.after)]
        if groups[0] != groups[1]:
            raise ValueError("Use the same document family on both sides")
        result = compare(paragraphs(args.before), paragraphs(args.after))
    except (OSError, ValueError, BadZipFile, ElementTree.ParseError) as exc:
        parser.error(str(exc))
    print(json.dumps(result, ensure_ascii=True, indent=2))
    return int(bool(result["review"]))


if __name__ == "__main__":
    raise SystemExit(main())
