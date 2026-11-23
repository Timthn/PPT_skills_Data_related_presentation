"""Index editable PowerPoint slides and find candidate layouts by their content job."""

import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path
import posixpath
import re
from xml.etree import ElementTree as ET
from zipfile import ZipFile


ASSETS = Path(__file__).resolve().parents[1] / "assets"
CATALOG = ASSETS / "catalog.json"
NS = {
    "p": "http://schemas.openxmlformats.org/presentationml/2006/main",
    "a": "http://schemas.openxmlformats.org/drawingml/2006/main",
    "r": "http://schemas.openxmlformats.org/officeDocument/2006/relationships",
}
GROUP_SIZE = 24
TERM = re.compile(r"[a-z0-9]+")
STOP_WORDS = set("a an and by for from in of on or the to with use using".split())


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def package_target(owner, target):
    if target.startswith("/"):
        return target.lstrip("/")
    return posixpath.normpath(posixpath.join(posixpath.dirname(owner), target))


def relationships(archive, owner):
    dirname, basename = posixpath.split(owner)
    part = posixpath.join(dirname, "_rels", basename + ".rels")
    if part not in archive.namelist():
        return []
    return list(ET.fromstring(archive.read(part)))


def paragraphs(element):
    for node in element.findall(".//a:p", NS):
        text = "".join(t.text or "" for t in node.findall(".//a:t", NS)).strip()
        if text:
            yield re.sub(r"\s+", " ", text)


def slide_contents(root):
    tree = root.find("p:cSld/p:spTree", NS)
    titles = []
    text_blocks = []
    for shape in tree.findall(".//p:sp", NS):
        name = shape.find("p:nvSpPr/p:cNvPr", NS)
        if name is not None and name.get("name", "").startswith("Section footer"):
            continue
        content = list(paragraphs(shape))
        if not content:
            continue
        placeholder = shape.find("p:nvSpPr/p:nvPr/p:ph", NS)
        if placeholder is not None and placeholder.get("type") in {"title", "ctrTitle"}:
            titles.extend(content)
        text_blocks.extend(content)
    general = [t for t in text_blocks if len(t)>3 and not t.startswith(("Source:", "‹#›"))]
    known_title = titles[0] if titles else next((t for t in general if len(t)>14), "")
    return known_title, " ".join(dict.fromkeys(general))[:900]


def read_deck(deck, notes, attach_previews):
    filename = ASSETS / deck["file"]
    with ZipFile(filename) as archive:
        owner = "ppt/presentation.xml"
        root = ET.fromstring(archive.read(owner))
        links = {x.attrib["Id"]: x.attrib["Target"] for x in relationships(archive, owner)}
        roster = root.findall("p:sldIdLst/p:sldId", NS)
        for number, slide in enumerate(roster, 1):
            part = package_target(owner, links[slide.attrib[f"{{{NS['r']}}}id"]])
            xml = ET.fromstring(archive.read(part))
            title, excerpt = slide_contents(xml)
            note = notes.get(deck["id"], {}).get(str(number), {})
            kinds = Counter()
            for element in xml.iter():
                short = element.tag.rsplit("}", 1)[-1]
                if short in {"chart", "tbl", "pic", "cxnSp"}:
                    kinds[{"chart": "chart", "tbl": "table", "pic": "picture", "cxnSp": "connector"}[short]] += 1
            record = {
                "deck": deck["id"], "slide": number, "title": note.get("title") or title or f"Slide {number}",
                "tags": note.get("tags", []), "use": note.get("use", ""), "objects": dict(kinds),
                "excerpt": excerpt,
            }
            source_page = note.get("original_slide")
            if source_page:
                record["original_slide"] = source_page
            if attach_previews:
                group, slot = divmod(number-1, GROUP_SIZE)
                record["preview_sheet"] = f"previews/{deck['id']}-{group+1:02}.jpg"
                record["preview_slot"] = slot+1
            yield record


def create_sheets(records, renders):
    # Pillow is only needed when regenerating the checked-in JPEG previews.
    from PIL import Image, ImageDraw

    sheets = {}
    for card in records:
        sheets.setdefault(card["preview_sheet"], []).append(card)
    for sheet, cards in sheets.items():
        preview = Image.new("RGB", (1280, 1224), "#e7edf1")
        draw = ImageDraw.Draw(preview)
        for card in cards:
            row, col = divmod(card["preview_slot"]-1, 4)
            x, y = col*320, row*204
            png = renders / card["deck"] / f"slide-{card['slide']:03}.png"
            with Image.open(png) as raster:
                image = raster.convert("RGB")
                image.thumbnail((304, 174), Image.Resampling.LANCZOS)
                preview.paste(image, (x+8+(304-image.width)//2, y+7+(174-image.height)//2))
            draw.text((x+8, y+184), f"{card['deck']} / {card['slide']:03}", fill="#203443")
        target = ASSETS / sheet
        target.parent.mkdir(parents=True, exist_ok=True)
        preview.save(target, quality=84, optimize=True)


def build(renders):
    sources = read_json(ASSETS / "library-sources.json")
    notes = read_json(ASSETS / "layout-hints.json")
    previous = read_json(CATALOG) if CATALOG.exists() else {"sources": [], "slides": []}
    old_sources = {d["id"]: d.get("sha256") for d in previous["sources"]}
    old_previews = {r["deck"] for r in previous["slides"] if r.get("preview_sheet")}
    records = []
    for deck in sources:
        deck["sha256"] = hashlib.sha256((ASSETS / deck["file"]).read_bytes()).hexdigest()
        same_previews = deck["id"] in old_previews and old_sources.get(deck["id"]) == deck["sha256"]
        records.extend(read_deck(deck, notes, renders is not None or same_previews))
    if renders is not None:
        create_sheets(records, renders)
    CATALOG.write_text(json.dumps({"sources": sources, "slides": records}, ensure_ascii=False, indent=2)+"\n", encoding="utf-8")
    return Counter(row["deck"] for row in records)


def tokens(text):
    return set(TERM.findall(text.lower())) - STOP_WORDS


def rank(rows, query, deck=None):
    terms = tokens(query)
    scored = []
    for row in rows:
        if deck and row["deck"] != deck:
            continue
        groups = (
            (8, " ".join(row["tags"])), (5, row["title"]), (3, row["use"]),
            (2, " ".join(row["objects"])), (1, row["excerpt"]),
        )
        score = sum(weight*len(terms & tokens(text)) for weight, text in groups)
        if score:
            scored.append((score, row))
    return [row for _, row in sorted(scored, key=lambda pair: (-pair[0], pair[1]["deck"], pair[1]["slide"]))]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    actions = parser.add_subparsers(dest="action", required=True)
    build_parser = actions.add_parser("build", help="Regenerate slide order, search metadata, and optional contact sheets.")
    build_parser.add_argument("--renders", type=Path, help="Folder created by render-library.ps1. Requires Pillow for sheets.")
    search_parser = actions.add_parser("search", help="Find layouts using English terms for the slide's job and chart type.")
    search_parser.add_argument("query")
    search_parser.add_argument("--deck", help="Optional source ID, such as slideworks or forecasting.")
    search_parser.add_argument("--limit", type=int, default=6)
    search_parser.add_argument("--json", action="store_true")
    args = parser.parse_args()
    if args.action == "build":
        print(dict(build(args.renders)))
        return
    library = read_json(CATALOG)
    files = {d["id"]: d["file"] for d in library["sources"]}
    if args.deck and args.deck not in files:
        parser.error("unknown deck: " + args.deck)
    if args.limit < 1:
        parser.error("--limit must be at least 1")
    candidates = rank(library["slides"], args.query, args.deck)[:args.limit]
    if args.json:
        print(json.dumps(candidates, ensure_ascii=False, indent=2))
        return
    if not candidates:
        print("No exact keyword candidates. Try a translated or broader query, or browse the contact sheets.")
    for row in candidates:
        print(f"{row['deck']} {row['slide']:03d} | {row['title']}")
        print(f"  PPTX: {files[row['deck']]}")
        if row["use"]:
            print(f"  Use: {row['use']}")
        if "preview_sheet" in row:
            print(f"  Preview: {row['preview_sheet']} | tile {row['preview_slot']}")


if __name__ == "__main__":
    main()
