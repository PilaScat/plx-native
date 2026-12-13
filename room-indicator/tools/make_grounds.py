import sys
from pathlib import Path

from PIL import Image, ImageChops

GROUNDS = Path(sys.argv[1]) / "grounds"
CHIP_BAND = (80, 40, 340, 140)


def main():
    rest = Image.open(GROUNDS / "c-home.png").convert("RGB")
    chip = Image.open(GROUNDS / "c-home-chip.png").convert("RGB")
    changed = ImageChops.difference(rest, chip).convert("L").point(lambda v: 255 if v > 6 else 0)
    outside = changed.copy()
    outside.paste(0, CHIP_BAND)
    outside.paste(0, (80, 600, 340, 760))
    if outside.getbbox() is not None:
        raise SystemExit(f"c-home and c-home-chip differ outside the chip and the Play button: {outside.getbbox()}")
    unfocused = chip.copy()
    unfocused.paste(rest.crop(CHIP_BAND), CHIP_BAND[:2])
    unfocused.save(GROUNDS / "c-home-nofocus.png", optimize=True)
    print("c-home-nofocus.png: c-home-chip with the chip band of c-home", CHIP_BAND)


main()
