"""Draw the light poles' own picture: python tools/pole_picture.py

The videos have the track's light poles a pale grey from top to foot (2022-09 from above, 2026-11 from beside one at the
paddock's house), not the brown of the editor's wooden poles. This draws source/textures/models/ClubPole.png, a metre of
such a pole: pale grey, streaked down its length, a few darker rings round it. It takes the place of the editor's own
picture of that name on every pole of the track (wood_light_pole and its kin); the poles' shapes stay the editor's.
"""
from pathlib import Path

import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "source" / "textures" / "models" / "ClubPole.png"
SIZE = 256
GREY = (150, 149, 142)
SEED = 17


def main():
    rng = np.random.default_rng(SEED)
    # (streaks down the pole: a row of random columns, smoothed across, the same all the way down so the picture repeats)
    cols = rng.normal(0, 1, SIZE)
    kernel = np.exp(-0.5 * (np.arange(-8, 9) / 3.0) ** 2)
    streak = np.convolve(np.concatenate([cols[-8:], cols, cols[:8]]), kernel / kernel.sum(), mode="valid")
    shade = 1 + 0.10 * streak[None, :] / np.abs(streak).max() + 0.035 * rng.normal(0, 1, (SIZE, SIZE))
    # (two faint darker rings in the metre, where the weather gathers)
    v = np.arange(SIZE)[:, None] / SIZE
    for at, deep in ((0.31, 0.07), (0.78, 0.05)):
        shade -= deep * np.exp(-0.5 * ((v - at) / 0.012) ** 2)
    px = np.clip(np.array(GREY)[None, None, :] * shade[:, :, None], 0, 255).astype(np.uint8)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    Image.fromarray(px, "RGB").save(OUT)
    print(f"{OUT.relative_to(ROOT)}: {SIZE} x {SIZE}")


if __name__ == "__main__":
    main()
