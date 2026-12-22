"""Render matched observations and report the mean within-pair change."""
import argparse
from collections import Counter
from data_plot import canvas, export
from decimal import Decimal
from pathlib import Path

from research_check import number, profile, rows


def paired(path, pair, group, value, before, after):
    if before == after or len({pair, group, value}) != 3:
        raise ValueError("Use separate columns and two distinct conditions")
    info = profile(path, group, pair)["pairing"]
    if info["conditions"] != 2 or info["repeated_cells"] or info["incomplete_subjects"]:
        raise ValueError("Expected one observation per subject in each of two conditions")
    values = {}
    for row in rows(path):
        values.setdefault(row[pair], {})[row[group]] = number(row[value])
    return [(v[before], v[after]) for v in values.values()]


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("source", type=Path)
    p.add_argument("output", type=Path)
    for key in ("pair", "group", "value", "before", "after", "ylabel"):
        p.add_argument("--" + key, required=True)
    p.add_argument("--font")
    args = p.parse_args()
    try:
        data = paired(args.source, args.pair, args.group, args.value, args.before, args.after)
        fig, ax = canvas(args.font)
    except (ValueError, OSError, KeyError, ImportError) as exc:
        p.error(str(exc))
    for line in data:
        ax.plot([0, 1], list(map(float, line)), color="#646464", lw=1)
    for x in (0, 1):
        for y, count in Counter(line[x] for line in data).items():
            ax.scatter(x, float(y), s=16, color="black", zorder=3)
            if count > 1:
                ax.annotate(f"×{count}", (x, float(y)), xytext=(6 if x else -6, 0),
                            textcoords="offset points", va="center", ha="left" if x else "right")
    ax.set_xticks([0, 1], [args.before, args.after])
    ax.set_xlim(-0.24, 1.24)
    ax.set_ylabel(args.ylabel)
    delta = sum((b - a for a, b in data), Decimal(0)) / len(data)
    report = {"n_pairs": len(data), "from": args.before, "to": args.after,
              "value": args.value, "mean_paired_change": str(delta)}
    try:
        export(fig, args.source, args.output, "paired", report)
    except (ValueError, OSError, Warning) as exc:
        p.error(str(exc))


if __name__ == "__main__":
    main()
