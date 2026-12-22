"""Rank local figure references, export offline previews and save explicit feedback."""
import argparse
import base64
import html
import io
import json
from pathlib import Path

CHOICES = ("like", "reject", "neutral", "select")
MAX_IMAGES = 60


def validate(catalog):
    if not isinstance(catalog, dict) or not isinstance(catalog.get("items"), list):
        raise ValueError("Expected a catalog with an items list")
    index = {}
    for entry in catalog["items"]:
        for field in ("id", "kind", "source", "rights", "borrow"):
            if not isinstance(entry[field], str) or not entry[field].strip():
                raise ValueError(f"Missing {field}")
        uid = entry["id"]
        if uid in index:
            raise ValueError("Duplicate reference id")
        index[uid] = entry
        if not isinstance(entry["tags"], list) or not all(isinstance(s, str) for s in entry["tags"]):
            raise ValueError("Expected a list of tags")
    for scope, values in catalog.get("feedback", {}).items():
        group, _, name = scope.partition("/")
        if scope != "global" and (group not in ("kind", "task") or not name.strip()):
            raise ValueError("Unknown feedback scope")
        for uid, pref in values.items():
            if uid not in index or (group == "kind" and index[uid]["kind"] != name):
                raise ValueError("Feedback does not match catalog")
            if pref not in CHOICES or (pref == "select" and group != "task"):
                raise ValueError("Invalid feedback or selection scope")
    return index


def update(catalog, kind, task, changes):
    index = validate(catalog)
    for level, uid, pref in changes:
        if uid not in index or index[uid]["kind"] != kind:
            raise ValueError("Unknown id for this kind")
        scopes = {"global": "global", "kind": "kind/" + kind, "task": "task/" + task}
        values = catalog.setdefault("feedback", {}).setdefault(scopes[level], {})
        if pref == "clear":
            values.pop(uid, None)
        else:
            values[uid] = pref
    validate(catalog)


def rank(catalog, kind, task, tags):
    result = []
    for uid, entry in validate(catalog).items():
        if entry["kind"] != kind:
            continue
        matches = sorted(set(entry["tags"]).intersection(tags))
        decision = "neutral"
        for scope in ("global", "kind/" + kind, "task/" + task):
            decision = catalog.get("feedback", {}).get(scope, {}).get(uid, decision)
        if decision != "reject":
            result.append(dict(entry, matched=matches, preference=decision,
                               score=len(matches) + int(decision == "like")))
    return sorted(result, key=lambda x: (x["preference"] != "select", -x["score"], x["id"]))


def thumbnail(base, name):
    if not isinstance(name, str) or ":" in name or "\\" in name or name.startswith("/"):
        raise ValueError("Use relative paths with forward slashes")
    path = (base / name).resolve()
    if not path.is_relative_to(base) or path.suffix.lower() not in (".png", ".jpg", ".jpeg"):
        raise ValueError("Only local PNG or JPEG files under the catalog folder are allowed")
    if not path.is_file() or path.stat().st_size > 16_000_000:
        raise ValueError("Missing image or image exceeds 16 MB")
    try:
        from PIL import Image
    except ImportError as exc:
        raise ValueError("Install Pillow to render local raster previews") from exc
    try:
        with Image.open(path, formats=["PNG", "JPEG"]) as img:
            if img.width * img.height > 24_000_000:
                raise ValueError("Image exceeds 24 megapixels")
            img.thumbnail((640, 420))
            canvas = Image.new("RGB", img.size, "white")
            rgba = img.convert("RGBA")
            canvas.paste(rgba, mask=rgba.getchannel("A"))
            buf = io.BytesIO()
            canvas.save(buf, format="PNG")
    except Image.DecompressionBombError as exc:
        raise ValueError("Image exceeds safety limit") from exc
    return base64.b64encode(buf.getvalue()).decode("ascii")


def preview(base, rows):
    if len(rows) > MAX_IMAGES:
        raise ValueError("Use --limit 60 or less for HTML previews")
    cards = []
    for row in rows:
        image = ""
        if "image" in row:
            image = '<img alt="Reference" src="data:image/png;base64,' + thumbnail(base, row["image"]) + '">'
        uid, pref, source, rights, borrow = (html.escape(row[k]) for k in
                                            ("id", "preference", "source", "rights", "borrow"))
        tags = html.escape(" · ".join(row["tags"]))
        cards.append(f"<article><b>{uid} · {pref}</b>{image}<p>{borrow}</p>"
                     f"<small>{tags}</small><footer>{source} · {rights}</footer></article>")
    return """<!doctype html><meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; img-src data:; style-src 'unsafe-inline'">
<title>Figure references</title><style>
body{background:#eee;font:17px/1.45 system-ui;margin:2rem}
main{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(340px,100%),1fr));gap:1rem}
article{background:white;padding:1.5rem;overflow-wrap:anywhere}
img{display:block;width:100%;height:260px;object-fit:contain;margin-top:1rem}
footer{border-top:1px solid #ccc;padding-top:.6rem;margin-top:1rem}
</style><main>""" + ("".join(cards) or "No matching references") + "</main>"


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("catalog", type=Path)
    p.add_argument("kind")
    p.add_argument("task")
    p.add_argument("tags", nargs="*")
    p.add_argument("--query", default="", help="Filter by id, tags, source or design notes")
    p.add_argument("--limit", type=int)
    p.add_argument("--set", nargs=3, action="append", metavar=("SCOPE", "ID", "VALUE"),
                   help="task/kind/global, id, like/reject/select (task only)/neutral/clear")
    p.add_argument("--save", type=Path, help="Write updated catalog beside original")
    p.add_argument("--html", type=Path, help="Write offline HTML cards with optional thumbnails")
    p.add_argument("--bundle", type=Path, help="Export selected metadata before search and limit")
    args = p.parse_args()
    try:
        if bool(args.set) != bool(args.save):
            p.error("Use --set together with --save")
        base = args.catalog.resolve().parent
        if args.save and args.save.resolve().parent != base:
            p.error("Keep the new catalog beside the original to preserve image paths")
        if args.limit is not None and args.limit < 1:
            p.error("Limit must be positive")
        data = json.loads(args.catalog.read_text("utf-8-sig"))
        if args.set:
            update(data, args.kind, args.task, args.set)
        ranked = rank(data, args.kind, args.task, args.tags)
        rows = [r for r in ranked if args.query.casefold() in
                " ".join([r["id"], *r["tags"], r["source"], r["borrow"]]).casefold()][:args.limit]
        outputs = []
        if args.save:
            outputs.append((args.save, ".json", json.dumps(data, indent=2)))
        if args.bundle:
            selected = [r for r in ranked if r["preference"] == "select"]
            if not selected:
                p.error("No selected references for this task and kind")
            outputs.append((args.bundle, ".json", json.dumps({"task": args.task, "kind": args.kind,
                                                              "items": selected}, indent=2)))
        if args.html:
            outputs.append((args.html, ".html", preview(base, rows)))
        if len({path.resolve() for path, _, _ in outputs}) != len(outputs):
            p.error("Choose distinct output files")
        for path, suffix, _ in outputs:
            if path.exists() or path.suffix.lower() != suffix or not path.parent.is_dir():
                p.error(f"Expected a fresh {suffix} path in an existing directory")
        for path, _, content in outputs:
            with path.open("x", encoding="utf-8") as stream:
                stream.write(content + "\n")
        print(json.dumps(rows, indent=2))
    except (ValueError, TypeError, KeyError, AttributeError, OSError, RecursionError) as exc:
        p.error(str(exc))


if __name__ == "__main__":
    main()
