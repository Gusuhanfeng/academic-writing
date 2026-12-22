"""Small, explicit CSV plots with shared export and visible-data checks."""
import argparse
from collections import Counter
import csv
import hashlib
import json
from pathlib import Path
from statistics import median
import warnings

from research_check import MISSING, number, rows


def prepare(source, kind, x, y):
    if kind not in {"scatter", "line", "strip", "ecdf"}:
        raise ValueError("Unknown chart")
    if kind == "ecdf":
        if y:
            raise ValueError("ECDF requires x alone")
    elif not y or y == x:
        raise ValueError("Specify two different columns")
    points = []
    for row in rows(source):
        if row[x].casefold() in MISSING:
            raise ValueError("Resolve missing x before plotting")
        a = row[x] if kind == "strip" else number(row[x])
        points.append((a, number(row[y]) if y else None))
    if kind == "line":
        points.sort()
        if len(points) < 2 or len({a for a, _ in points}) != len(points):
            raise ValueError("Use at least two unique x positions for a single series")
    if kind == "strip" and len({a for a, _ in points}) > 12:
        raise ValueError("Facet more than twelve categories before drawing")
    return points


def canvas(font=None):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib import font_manager
    if font:
        font_manager.findfont(font, fallback_to_default=False)
        plt.rcParams["font.family"] = font
    plt.rcParams.update({"font.size": 9, "pdf.fonttype": 42, "text.parse_math": False})
    fig, ax = plt.subplots(figsize=(85 / 25.4, 70 / 25.4), layout="constrained")
    ax.spines[["top", "right"]].set_visible(False)
    return fig, ax


def export(fig, source, output, stem, report):
    import matplotlib.pyplot as plt
    try:
        with warnings.catch_warnings():
            warnings.filterwarnings("error", message="Glyph .*missing.*")
            warnings.filterwarnings("error", message=".*layout not applied.*")
            fig.canvas.draw()
            renderer = fig.canvas.get_renderer()
            def ticks(axis):
                low, high = sorted(axis.get_view_interval())
                return [t for pos, t in zip(axis.get_majorticklocs(), axis.get_majorticklabels())
                        if low <= pos <= high and t.get_visible()]

            texts = [t for ax in fig.axes for t in
                     [ax.xaxis.label, ax.yaxis.label, ax.title, *ax.texts,
                      *ticks(ax.xaxis), *ticks(ax.yaxis)]
                     if t.get_visible() and t.get_text()]
            for t in texts:
                box = t.get_window_extent(renderer)
                if not fig.bbox.padded(1).contains(*box.min) or not fig.bbox.padded(1).contains(*box.max):
                    raise ValueError("Text exceeds canvas. Shorten labels or change layout")
            for ax in fig.axes:
                for labels in (ticks(ax.xaxis), ticks(ax.yaxis)):
                    boxes = [t.get_window_extent(renderer) for t in labels if t.get_visible()]
                    if any(b.overlaps(c) for b, c in zip(boxes, boxes[1:])):
                        raise ValueError("Adjacent tick labels overlap. Shorten labels or facet")
            output.mkdir()
            for ext in ("svg", "pdf", "png"):
                fig.savefig(output / (stem + "." + ext), dpi=360)
            report.update(source_sha256=hashlib.sha256(source.read_bytes()).hexdigest(),
                          design_mm=85, min_pt=min(t.get_fontsize() for t in texts),
                          png=stem + ".png", visual_review="pending")
            qa = {"id": stem, "design_mm": report["design_mm"], "min_pt": report["min_pt"],
                  "png": report["png"], "width_mm": 85, "required_pt": 8, "required_ppi": 300}
            (output / "qa.json").write_text(json.dumps({"figures": [qa]}, indent=2), encoding="utf-8")
            (output / "summary.json").write_text(json.dumps(report, indent=2), encoding="utf-8")
    finally:
        plt.close(fig)


def draw(args):
    points = prepare(args.source, args.kind, args.x, args.y)
    fig, ax = canvas(args.font)
    report = {"chart": args.kind, "x": args.x, "y": args.y, "n_rows": len(points),
              "duplicate_coordinates": len(points) - len(set(points))}
    if args.kind == "strip":
        groups = list(dict.fromkeys(a for a, b in points))
        for i, group in enumerate(groups):
            ys = sorted(float(b) for a, b in points if a == group)
            seen = Counter()
            total = Counter(ys)
            xs = []
            for y in ys:
                xs.append(i + 0.35 * ((seen[y] + 0.5) / total[y] - 0.5))
                seen[y] += 1
            ax.scatter(xs, ys, alpha=.62, s=13, color="#245A79")
            ax.hlines(median(ys), i-.24, i+.24, color="black", lw=1.4)
        ax.set_xticks(range(len(groups)), groups)
        report["bar"] = "median"
    elif args.kind == "ecdf":
        counts = Counter(x for x, _ in points)
        xs = sorted(counts)
        cumulative = [0]
        for x in xs:
            cumulative.append(cumulative[-1] + counts[x])
        ax.step([float(xs[0])] + list(map(float, xs)), [n / len(points) for n in cumulative],
                where="post", color="#245A79")
        ax.set_ylim(-.03, 1.03)
    else:
        x, y = zip(*points)
        if args.kind == "scatter":
            ax.scatter(list(map(float, x)), list(map(float, y)), color="#245A79", alpha=.55, s=14)
        else:
            ax.plot(list(map(float, x)), list(map(float, y)), ".-", color="#245A79")
    ax.set_xlabel(args.xlabel or args.x)
    ax.set_ylabel(args.ylabel or args.y or "Cumulative proportion")
    export(fig, args.source, args.output, args.kind, report)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("kind", choices=("scatter", "line", "strip", "ecdf"))
    p.add_argument("source", type=Path)
    p.add_argument("output", type=Path)
    p.add_argument("--x", required=True)
    for key in ("y", "xlabel", "ylabel", "font"):
        p.add_argument("--" + key)
    try:
        draw(p.parse_args())
    except (ValueError, KeyError, OSError, Warning, csv.Error, ImportError) as exc:
        p.error(str(exc))
