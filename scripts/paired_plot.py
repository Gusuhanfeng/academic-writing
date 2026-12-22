"""Render matched observations and report the mean within-pair change."""
import argparse
from collections import Counter
import json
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
    args = p.parse_args()
    try:
        data = paired(args.source, args.pair, args.group, args.value, args.before, args.after)
        args.output.mkdir()
    except (ValueError, OSError, KeyError) as exc:
        p.error(str(exc))
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    plt.rcParams.update({"font.size": 9, "pdf.fonttype": 42, "text.parse_math": False})
    fig, ax = plt.subplots(figsize=(85 / 25.4, 70 / 25.4), layout="constrained")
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
    ax.spines[["top", "right"]].set_visible(False)
    for ext in ("svg", "pdf", "png"):
        fig.savefig(args.output / ("paired." + ext), dpi=360)
    plt.close(fig)
    delta = sum((b - a for a, b in data), Decimal(0)) / len(data)
    report = {"n_pairs": len(data), "from": args.before, "to": args.after,
              "value": args.value, "mean_paired_change": str(delta)}
    (args.output / "summary.json").write_text(json.dumps(report, indent=2), encoding="utf-8")


if __name__ == "__main__":
    main()
