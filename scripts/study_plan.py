"""Read a study manifest and emit a handoff. Never execute recorded commands."""
import argparse
import csv
import hashlib
import json
from pathlib import Path
from xml.etree.ElementTree import ParseError
from zipfile import BadZipFile

from research_check import local, verify


def digest(path):
    """Normalize CRLF to LF for portable text evidence."""
    return hashlib.sha256(path.read_bytes().replace(b"\r\n", b"\n")).hexdigest()


def count(value):
    if type(value) is not int or value < 0:
        raise ValueError("Expected nonnegative integer units")
    return value


def label(value):
    if not isinstance(value, str) or not value.strip():
        raise ValueError("Expected a nonempty string")
    return value


def labels(values):
    if not isinstance(values, list) or not values or len(set(map(label, values))) != len(values):
        raise ValueError("Expected a nonempty list of distinct labels")
    return values


def index(items):
    if not isinstance(items, list) or not items:
        raise ValueError("Expected one or more records")
    result = {label(item["id"]): item for item in items}
    if len(result) != len(items):
        raise ValueError("Duplicate record ID")
    return result


def screening(flow):
    """Reconcile report counts. A study may have several reports."""
    if not isinstance(flow["excluded"], dict):
        raise ValueError("Expected exclusion reasons and counts")
    total = count(flow["retrieved"])
    for key in ("duplicates", "screened_out", "unavailable"):
        total -= count(flow[key])
    total -= sum(count(n) for n in flow["excluded"].values())
    count(flow["studies"])  # Reports and studies can have a many-to-many relation.
    return total == count(flow["included_reports"])


def inspect(path):
    root = path.resolve().parent
    plan = json.loads(path.read_text("utf-8-sig"))
    runs = index(plan["runs"])
    claims = index(plan["claims"])
    remaining = count(plan["budget"])
    errors, active, failed, pending, sections = [], [], [], [], {}
    evidence = {}
    if "screening" in plan and not screening(plan["screening"]):
        errors.append("Screening counts do not reconcile")
    for uid, run in runs.items():
        label(run["config"])
        cost = count(run["cost"])
        state = run["status"]
        if state == "planned":
            pending.append(uid)
        elif state in ("running", "failed", "done"):
            remaining -= cost
            if state == "running":
                active.append(uid)
            elif state == "failed":
                failed.append({"id": uid, "reason": label(run["reason"])})
        else:
            raise ValueError(f"Unknown run status for {uid}")
        if "input" in run or "input_sha256_lf" in run:
            if digest(local(root, run["input"])) != run["input_sha256_lf"]:
                errors.append(f"{uid}: input changed")
        if state == "done":
            output = local(root, run["output"])
            if digest(output) != run["sha256_lf"]:
                errors.append(f"{uid}: output changed")
            evidence[uid] = hashlib.sha256(output.read_bytes()).hexdigest()
    if remaining < 0:
        errors.append("Budget exceeded")

    checks = {}
    if "checks" in plan:
        review = verify(local(root, plan["checks"]))
        errors.extend(review["errors"])
        checks = {row["id"]: row for row in review["checks"] if "sources_sha256" in row}
    for uid, claim in claims.items():
        sources = labels(claim["runs"])
        if set(sources) - runs.keys():
            raise ValueError(f"{uid}: unknown run")
        status = claim["status"]
        if status not in ("observed", "hypothesis"):
            raise ValueError(f"{uid}: unknown claim status")
        if status == "observed" and set(sources) - evidence.keys():
            errors.append(f"{uid}: observed claim needs completed runs")
        if "check" in claim:
            check = checks[claim["check"]]
            if set(check["sources_sha256"]) != {evidence.get(s) for s in sources}:
                errors.append(f"{uid}: numerical check and run evidence differ")
        for section in labels(claim["destinations"]):
            sections.setdefault(section, []).append({
                "claim": uid, "status": status, "runs": sources, "limit": label(claim["limit"])
            })
    if errors:
        action = "repair records before reuse"
    elif active:
        action = "inspect running jobs before resuming"
    elif not pending:
        action = "review evidence and outstanding hypotheses"
    elif runs[pending[0]]["cost"] > remaining or not remaining:
        action = "stop at budget"
    else:
        action = "review planned configuration and check live jobs"
    return {"question": label(plan["question"]), "remaining": remaining, "active": active,
            "failures": failed, "planned": pending, "next": action, "errors": errors,
            "sections": {} if errors else sections}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("study", type=Path)
    args = parser.parse_args()
    try:
        report = inspect(args.study)
    except (OSError, TypeError, ValueError, KeyError, AttributeError, ArithmeticError,
            BadZipFile, ParseError, csv.Error, RecursionError) as exc:
        parser.error(str(exc))
    print(json.dumps(report, indent=2))
    return int(bool(report["errors"]))


if __name__ == "__main__":
    raise SystemExit(main())
