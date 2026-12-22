"""Rank local visual references. Never fetch content or persist implicit choices."""
import argparse
import json
from pathlib import Path


def rank(catalog, kind, task, tags):
    entries = catalog["items"]
    seen = set()
    result = []
    for entry in entries:
        uid = entry["id"]
        for field in ("id", "kind", "source", "rights", "borrow"):
            if not isinstance(entry[field], str) or not entry[field].strip():
                raise ValueError(f"Missing {field}")
        if uid in seen:
            raise ValueError("Duplicate reference id")
        seen.add(uid)
        if entry["kind"] != kind:
            continue
        styles = entry["tags"]
        if not isinstance(styles, list) or not all(isinstance(s, str) for s in styles):
            raise ValueError("Expected a list of tags")
        matches = sorted(set(styles).intersection(tags))
        score = len(matches)
        decision = "neutral"
        for scope in ("global", "kind/" + kind, "task/" + task):
            pref = catalog.get("feedback", {}).get(scope, {}).get(uid)
            if pref is not None:
                if pref not in ("like", "reject", "neutral", "select") or (
                        pref == "select" and not scope.startswith("task/")):
                    raise ValueError("Invalid feedback or selection scope")
                decision = pref
        if decision != "reject":
            result.append(dict(entry, matched=matches, preference=decision,
                               score=score + int(decision == "like")))
    return sorted(result, key=lambda x: (x["preference"] != "select", -x["score"], x["id"]))


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("catalog", type=Path)
    parser.add_argument("kind")
    parser.add_argument("task")
    parser.add_argument("tags", nargs="*")
    args = parser.parse_args()
    try:
        data = json.loads(args.catalog.read_text("utf-8-sig"))
        print(json.dumps(rank(data, args.kind, args.task, args.tags), indent=2))
    except (ValueError, TypeError, KeyError, AttributeError, OSError) as exc:
        parser.error(str(exc))
