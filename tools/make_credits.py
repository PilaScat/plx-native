import sys
from pathlib import Path

repo = Path(sys.argv[1])
out = Path(sys.argv[2])
wanted = [
    ("Sintel (video)", "Boards 2-5, 11-13, 15 and 17-20: a paused frame of the film under the player."),
    ("Sintel (backdrop)", "Board 1: the Home hero; boards 6-10, 14 and 16: the page ground, a blur of the Settings page, whose colours come from this backdrop."),
    ("Sintel (poster)", "Board 1: the Home hero's clear logo and the Continue Watching still."),
    ("Spring (backdrop)", "Board 1: a Continue Watching still."),
    ("Spring (poster)", "Board 1: the clear logo on that still."),
    ("Tears of Steel (backdrop)", "Board 1: a Continue Watching still."),
    ("Tears of Steel (clear logo", "Board 1: the clear logo on that still."),
    ("Metropolis (backdrop)", "Board 1: a Continue Watching still."),
]
rows = [line for line in (repo / "docs/screenshots/CREDITS.md").read_text(encoding="utf-8").splitlines() if line.startswith("| ")]
header = rows[0]
picked = []
for prefix, where in wanted:
    match = [row for row in rows if row.startswith(f"| {prefix}")]
    if len(match) != 1:
        sys.exit(f"{prefix}: {len(match)} rows")
    picked.append((match[0], where))
text = [
    "# Credits",
    "",
    "The boards are mockups. Under each one is a frame of the PlxNative simulator, rendered against the",
    "repository's demo library (`tests/screenshots/scenes.json`, `tools/screenshots.py`), with the Watch Party",
    "interface drawn over it in HTML. Every picture in those frames comes from an openly licensed or",
    "public-domain work, listed below with the board that shows it. The rows are copied from",
    "`docs/screenshots/CREDITS.md` of PlxNative.",
    "",
    "Changes made to them: the frames are cropped by the simulator as in the documentation screenshots,",
    "dimmed, blurred where noted, and overlaid with interface elements drawn for these mockups.",
    "",
    header.rstrip() + " Used on |",
    "| --- | --- | --- | --- | --- |",
]
for row, where in picked:
    text.append(row.rstrip() + f" {where} |")
text += [
    "",
    "The type is Inter (`fonts/appfont.ttf`, `fonts/appfont-bold.ttf`), copyright 2016 The Inter Project",
    "Authors, under the SIL Open Font License 1.1, whose text is `fonts/OFL.txt`.",
    "",
]
out.write_text("\n".join(text), encoding="utf-8")
print(len(picked), "works")
