import re
import sys
from html import escape
from pathlib import Path

ROOT = Path(sys.argv[1])
BOARDS = ROOT / "boards"
ICONS = ROOT / "icons"
CHIP_CAP_RIGHT_REST = 172
CHIP_CAP_RIGHT_SAM = 269
BAND_AIR = 16
PEOPLE = "3 in room"


def glyph(file, stroked=False):
    text = (ICONS / file).read_text(encoding="utf-8")
    view = re.search(r'viewBox="([^"]+)"', text).group(1)
    inner = re.search(r"<svg[^>]*>(.*)</svg>", text, re.S).group(1)
    inner = re.sub(r'<path d="M0 0h24v24H0(V0)?z" fill="none"/>', "", inner)
    inner = re.sub(r'\s(fill|stroke)="#ffffff"', "", inner).strip()
    if stroked:
        attrs = re.search(r"<svg([^>]*)>", text).group(1)
        width = re.search(r'stroke-width="([^"]+)"', attrs).group(1)
        return (f'<svg class="stroked" viewBox="{view}" stroke-width="{width}" stroke-linecap="round" '
                f'stroke-linejoin="round">{inner}</svg>')
    return f'<svg viewBox="{view}">{inner}</svg>'


MARKS = {
    "group": glyph("material-icons-group.svg"),
    "symbols": glyph("material-symbols-rounded-group-fill.svg"),
    "crowd": glyph("crowd.svg"),
    "agreement": glyph("agreement.svg", stroked=True),
}


def button(left, mark="group", count=3, focus=False, label=""):
    classes = "cap" + (" focus" if focus else "")
    badge = f'<div class="count">{count}</div>' if count > 1 and not label else ""
    text = f'<span class="label">{escape(label)}</span>' if label else ""
    return f'<div class="{classes}" style="left:{left}px"><div class="disc">{MARKS[mark]}</div>{badge}{text}</div>'


def write(number, slug, title, ground, body):
    style = f" style=\"background-image: url('../grounds/{ground}')\"" if ground else ""
    html = ("<!doctype html><html lang=\"en\"><head><meta charset=\"utf-8\">"
            f"<title>{number:02d} · {escape(title)}</title>"
            '<link rel="stylesheet" href="../tokens.css"><link rel="stylesheet" href="../base.css">'
            '<link rel="stylesheet" href="../room.css"></head>'
            f"<body{style}>{body}</body></html>\n")
    (BOARDS / f"{number:02d}-{slug}.html").write_text(html, encoding="utf-8")


def cell(left, top, stage, name, note, tag=""):
    badge = f'<span class="tag">{escape(tag)}</span>' if tag else ""
    return (f'<div class="cell" style="left:{left}px;top:{top}px"><div class="stage">{stage}{badge}</div>'
            f'<div class="name">{escape(name)}</div><div class="note">{escape(note)}</div></div>')


def mark_sheet():
    columns = [96, 536, 976, 1416]
    glyphs = [
        ("group", "Material Icons “group”", "Proposed",
         "The set and licence of the chip’s own person glyph (user.svg, Apache-2.0): one more line in "
         "THIRD-PARTY-NOTICES.md."),
        ("symbols", "Material Symbols Rounded “group”, filled", "",
         "Plezy’s mark. Same licence, but a second Material set in assets/icons."),
        ("crowd", "Crowd (crowd.svg)", "",
         "Already in the app as the audience-rating mark, so the button would read as a score."),
        ("agreement", "Agreement (agreement.svg)", "",
         "Already in assets/icons and used nowhere. An outline, where the chip’s glyphs are filled."),
    ]
    parts = ['<div class="sheet"></div><h1 class="sheet-title">The mark</h1>',
             '<div class="lede">Each candidate in the room button at 1:1, and the glyph alone at 3×.</div>',
             '<div class="rowtitle" style="top:214px">Glyph</div>']
    for left, (mark, name, tag, note) in zip(columns, glyphs):
        stage = button(0, mark=mark) + f'<div class="big">{MARKS[mark]}</div>'
        parts.append(cell(left, 256, stage, name, note, tag))
    parts.append('<div class="rowtitle" style="top:624px">Count, with the proposed glyph</div>')
    counts = [
        (1, "1", "Alone in the room: no badge, as in Plezy."),
        (2, "2", ""),
        (3, "3", "The same number as the account menu’s “3 in room”."),
        (12, "12", "Two digits widen the plate to the left."),
    ]
    for left, (count, name, note) in zip(columns, counts):
        parts.append(cell(left, 666, button(0, count=count), name, note))
    return "".join(parts)


def main():
    BOARDS.mkdir(parents=True, exist_ok=True)
    at_rest = CHIP_CAP_RIGHT_REST + BAND_AIR
    write(1, "outside-room", "Outside a room: the bar as today", "o-home.png", "")
    write(2, "room-at-rest", "In a room: the room button beside the chip", "c-home.png", button(at_rest))
    write(3, "room-button-focus", "Focus on the room button", "c-home-nofocus.png",
          button(at_rest, focus=True, label=PEOPLE))
    write(4, "room-chip-focus", "Focus on the chip in a room", "c-home-chip.png",
          button(CHIP_CAP_RIGHT_SAM + BAND_AIR))
    write(5, "room-menu", "The account menu in a room", "c-menu.png", "")
    write(6, "room-search", "Search in a room", "o-nav.search.png", button(at_rest))
    write(7, "mark", "The mark", None, mark_sheet())
    print("\n".join(sorted(p.name for p in BOARDS.glob("*.html"))))


main()
