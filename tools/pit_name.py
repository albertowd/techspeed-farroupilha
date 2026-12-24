"""The name along the pit terrace's front, to the car park and the street, as the videos have it (2018, a walk along
it; April 2022, painted): Kartódromo Municipal de Farroupilha in raised letters of a wide square face, light blue with
dark sides, three slanted bars before and after it, and the kart club's round badge at its south end, on the middle
run's fascia.

The fascia is the editor's model pit_stalls_middle (its scripts/club.ts): a sheet over the whole of its front, 35.96 by
1.68 m, plain there; this is the track's own picture of it, source/textures/models/ClubFasciaName.png, read from its
south end:

    python tools/pit_name.py

The letters' face is Michroma (tools/fonts, the free match of the wide Eurostile of the real ones). Their sizes are
read from the videos against the stalls, not measured: capitals about 0.6 m, the whole about 24 m long.
"""

from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

import techspeed_brand as brand

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "source" / "textures" / "models" / "ClubFasciaName.png"
SIZE = (4096, 256)          # the picture
SHEET = (35.96, 1.68)       # the sheet it covers, metres
PX = 152                    # drawn at this many pixels a metre, both ways, then brought to the picture's size
FASCIA = (128, 131, 130)    # the editor's ClubFasciaGrey
BLUE = (120, 160, 200)      # the letters' faces and the bars'
NAVY = (30, 40, 70)         # their sides
GREEN = (74, 150, 96)       # the bars' upper edges
MIDDLE = 0.80               # the letters' middle, metres up the sheet
CAPS = 0.62
NAME = "Kartódromo Municipal de Farroupilha"


def _raised(img, mask, at, colour):
    """A shape (its mask) at a place, its dark side showing down and to the right of it."""
    side = Image.new("RGB", mask.size, NAVY)
    for d in range(1, 7):
        img.paste(side, (at[0] + d, at[1] + d), mask)
    img.paste(Image.new("RGB", mask.size, colour), at, mask)


def _slanted(left, right, top, bar, lean, y0, y1):
    """A bar's rows from y0 to y1, both its ends cut on the slant."""
    return [(left + lean * (bar - (y0 - top)), y0), (right - lean * (y0 - top), y0),
            (right - lean * (y1 - top), y1), (left + lean * (bar - (y1 - top)), y1)]


def _bars(height):
    """The three slanted bars: masks of their blue faces and of their green upper edges."""
    h = int(height * PX)
    w = int(1.3 * PX)
    face, edge = Image.new("L", (w, h), 0), Image.new("L", (w, h), 0)
    bar = h / 3.6
    lean = 0.75
    for i in range(3):
        top = i * (h - bar) / 2
        # each bar starts farther right than the one over it and ends at the same place: cut on the slant at both ends
        left = i * 0.2 * w
        ImageDraw.Draw(face).polygon(_slanted(left, w, top, bar, lean, top, top + bar), fill=255)
        ImageDraw.Draw(edge).polygon(_slanted(left, w, top, bar, lean, top, top + 0.3 * bar), fill=255)
    return face, edge


def _badge(across):
    """The kart club's badge: a white disc in a red ring, a yellow band inside it, FKC across its middle, the upper
    half of its letters salmon and the lower dark blue."""
    d = int(across * PX)
    ss = 3
    big = Image.new("RGBA", (d * ss, d * ss), (0, 0, 0, 0))
    draw = ImageDraw.Draw(big)
    for share, colour in ((1.0, (214, 70, 44)), (0.93, (240, 206, 70)), (0.74, (246, 244, 238))):
        r = share * d * ss / 2
        draw.ellipse([d * ss / 2 - r, d * ss / 2 - r, d * ss / 2 + r, d * ss / 2 + r], fill=colour)
    letters = brand.text("FKC", int(0.3 * d * ss), (226, 128, 104), stretch=1.0)
    foot = letters.crop((0, letters.height // 2, letters.width, letters.height))
    letters.paste(Image.new("RGBA", foot.size, (40, 50, 92, 255)), (0, letters.height // 2), foot.getchannel("A"))
    big.alpha_composite(letters, ((d * ss - letters.width) // 2, (d * ss - letters.height) // 2))
    for word, up in (("FARROUPILHA", 0.14), ("KART CLUBE", 0.80)):
        small = brand.text(word, int(0.05 * d * ss), (60, 50, 40), stretch=1.0)
        big.alpha_composite(small, ((d * ss - small.width) // 2, int(up * d * ss)))
    return big.resize((d, d), Image.LANCZOS)


def main():
    w, h = int(SHEET[0] * PX), int(SHEET[1] * PX)
    rng = np.random.default_rng(271)
    grain = rng.normal(0, 2.2, (h, w, 1))
    img = Image.fromarray(np.clip(np.array(FASCIA) + grain, 0, 255).astype(np.uint8), "RGB")
    words = brand.text(NAME, int(CAPS * PX), heavy=False).getchannel("A")
    face, edge = _bars(0.8)
    badge = _badge(0.95)
    gap = int(0.5 * PX)
    long = badge.width + gap + face.width + gap + words.width + gap + face.width
    x = (w - long) // 2
    middle = h - int(MIDDLE * PX)
    img.paste(badge, (x, middle - badge.height // 2), badge)
    x += badge.width + gap
    for at in (x, x + face.width + gap + words.width + gap):
        _raised(img, face, (at, middle - face.height // 2), BLUE)
        img.paste(Image.new("RGB", edge.size, GREEN), (at, middle - face.height // 2), edge)
    # the letters stand on the line the capitals stand on: the cut's foot is its descenders'
    capitals = brand.text("KMF", int(CAPS * PX), heavy=False).height
    _raised(img, words, (x + face.width + gap, middle - capitals // 2), BLUE)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    img.resize(SIZE, Image.LANCZOS).save(OUT, optimize=True)
    print("wrote", OUT.relative_to(ROOT).as_posix(), f"(the name and its marks {long / PX:.1f} m long)")


if __name__ == "__main__":
    main()
