"""The grass pavers behind the kerbs, from a photo of real ones (tools/reference/photos/20261219_173714.jpg).

    python tools/paver_picture.py ../top-race-editor/models/library/textures [another track's folder ...]

The folder is the editor's library's pictures. Written to source/textures, here and in each other track named
(Techspeed Velopark has the same pavers): KerbPavers.png, the colour, and KerbPavers_nm.png, its bumps, over the
editor's drawn ones of the same names. As those, the picture is 2.4 m each way: along the kerb it goes round, across it
lie the pavers and then, in its last 15 cm, their concrete edge, which stays the editor's.

Here also GrassPavers.png and GrassPavers_nm.png: the pavers alone, going round both ways, for a paved field of them (the
one inside the hairpin).

The photo's lattice is found hole by hole and straightened, its light evened, and the litter in its holes taken out.
Columns of it a block wide, as they are, upside down and mirrored, are laid side by side, seven to the picture, each
joined to the next along the line where the two differ least. The photo is kept locally only.
"""
import os
import sys

import numpy as np
from PIL import Image, ImageOps
from scipy import ndimage
from scipy.interpolate import RBFInterpolator

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PHOTO = os.path.join(ROOT, "tools", "reference", "photos", "20261219_173714.jpg")
SIZE, TILE, EDGE = 2048, 2.4, 0.15      # the picture's pixels, its metres, its concrete edge's (the editor's RAMP_PAVERS)
HOLES, ROWS = 14, 26                    # holes along the picture (two a block: 34 cm blocks), rows of them across it
# the lattice in the photo: a hole's middle, the way to the next one along and to the one below and half a hole along
FIRST, ALONG, DOWN = np.array([815.0, 2110.0]), np.array([297.0, -8.0]), np.array([150.0, 148.0])
HALF = 0.3                              # a hole's half diagonal along, a share of the way between two
CONCRETE = np.float32([142, 137, 127])  # the blocks' colour in the picture, beside the kerbs' own concrete
DEEP = 0.012                            # metres a hole's earth lies under the blocks' top
# the columns laid side by side, each two holes wide: where in the photo it begins (holes along from the first hole; its
# blocks meet at -0.5 and 1.5), mirrored, turned upside down. Every one has its blocks' joint in the same place.
COLUMNS = [(-2, 0, 0), (0, 0, 0), (1, 1, 1), (-2, 0, 1), (-1, 1, 0), (0, 0, 1), (1, 1, 0)]
UPPER = -8                              # the photo's rows above this one are too skewed in its left part
PX = SIZE // HOLES + 1                  # pixels between two holes along, as the columns are cut out


def light_of(a):
    return a.mean(-1)


def blockness(a):
    """How much each pixel is a block's concrete: light, and grey rather than green or straw."""
    grey = 1 - np.clip((a.max(-1) - a.min(-1) - 18) / 25, 0, 1)
    return ndimage.gaussian_filter(np.clip((light_of(a) - 80) / 45, 0, 1) * grey, 4)


def lattice(u, v):
    """The drawn lattice at (u holes along, v rows down): 1 on a block, 0 in a hole or on a joint."""
    row = np.round(v)
    off = np.abs((u - row / 2 + 0.5) % 1 - 0.5)
    here = off + np.abs(v - row) / 2
    beside = np.abs((u - (row + np.where(v > row, 1, -1)) / 2 + 0.5) % 1 - 0.5) + (1 - np.abs(v - row)) / 2
    return (np.minimum(here, beside) > HALF) & (np.abs(v - row) > 0.04)


def holes_of(solid):
    """Every hole of the photo: its place on the lattice (holes along, rows down), its place in the photo."""
    h, w = solid.shape
    n = 190
    y, x = np.mgrid[-n:n + 1:2, -n:n + 1:2]
    m = np.linalg.inv(np.stack([ALONG, DOWN], 1))
    a, b = m[0, 0] * x + m[0, 1] * y, m[1, 0] * x + m[1, 1] * y
    want = ndimage.gaussian_filter(lattice(a + b / 2, b).astype(np.float32), 2)
    found, todo = {}, [((0, 0), FIRST)]
    while todo:
        # (the nearest to the first, first: each guessed from those round it already found)
        todo.sort(key=lambda t: abs(t[0][0]) + abs(t[0][1]))
        (i, j), at = todo.pop(0)
        if (i, j) in found:
            continue
        near = [found[i + p, j + q] - p * ALONG - q * DOWN for p in (-1, 0, 1) for q in (-1, 0, 1) if (i + p, j + q) in found]
        at = np.mean(near, 0) if near else at
        if not (-60 < at[0] < w + 60 and -60 < at[1] < h + 60):
            continue
        best, to = -2.0, at
        for step, reach in ((8, 40), (2, 8)):
            mid = to
            for dy in range(-reach, reach + 1, step):
                for dx in range(-reach, reach + 1, step):
                    px, py = (mid[0] + dx + x).round().astype(int), (mid[1] + dy + y).round().astype(int)
                    ok = (px >= 0) & (px < w) & (py >= 0) & (py < h)
                    if ok.mean() < 0.45:
                        continue
                    s, t = solid[py[ok], px[ok]], want[ok]
                    s, t = s - s.mean(), t - t.mean()
                    r = (s * t).sum() / np.sqrt((s * s).sum() * (t * t).sum() + 1e-9)
                    r -= 0.0015 * np.hypot(mid[0] + dx - at[0], mid[1] + dy - at[1])
                    if r > best:
                        best, to = r, mid + (dx, dy)
        if best < 0.2:
            to = at
        found[i, j] = to
        todo += [((i + p, j + q), to + p * ALONG + q * DOWN) for p, q in ((1, 0), (-1, 0), (0, 1), (0, -1), (1, -1), (-1, 1))]
    return found


def straightened(a, found):
    """The photo with its lattice made regular, PX pixels between holes: the picture, which of it the photo has, and the
    lattice's (holes along, rows down) at its first pixel."""
    k = np.array([(i + j / 2, j) for i, j in found], float)
    to = np.array(list(found.values()))
    rough = np.stack([np.ones(len(k)), k[:, 0], k[:, 1], k[:, 0] * k[:, 1], k[:, 0] ** 2, k[:, 1] ** 2], 1)
    fit = np.linalg.lstsq(rough, to, rcond=None)[0]
    off = np.hypot(*(to - rough @ fit).T)
    good = off < 3 * np.median(off)
    print("%d holes, %d of them off the lattice; the rest within %.0f px" % (len(k), (~good).sum(), off[good].max()))
    warp = RBFInterpolator(k[good], to[good], smoothing=0.02, kernel="thin_plate_spline")
    row = PX * HOLES / ROWS * (TILE - EDGE) / TILE
    u0, v0 = np.floor(k.min(0)) - 1
    u1, v1 = np.ceil(k.max(0)) + 1
    gu, gv = np.arange(u0, u1 + 0.01, 0.25), np.arange(v0, v1 + 0.01, 0.25)
    grid = warp(np.stack(np.meshgrid(gu, gv), -1).reshape(-1, 2)).reshape(len(gv), len(gu), 2)
    y, x = np.mgrid[:int((v1 - v0) * row), :int((u1 - u0) * PX)]
    at = [ndimage.map_coordinates(grid[..., c], [y / row * 4, x / PX * 4], order=1, mode="nearest") for c in (1, 0)]
    # (the photo is finer than the picture: softened first, so its grain does not sparkle)
    soft = ndimage.gaussian_filter(a, (0.7, 0.7, 0))
    out = np.stack([ndimage.map_coordinates(soft[..., c], at, order=1, mode="nearest") for c in range(3)], -1)
    has = (at[0] >= 2) & (at[0] < a.shape[0] - 2) & (at[1] >= 2) & (at[1] < a.shape[1] - 2)
    return out, has, (u0, v0), row


def cleaned(a):
    """Without its litter: what is white, pink or orange among the earth and the grass, filled from round it."""
    r, g, b = np.moveaxis(ndimage.gaussian_filter(a, (1, 1, 0)), -1, 0)
    pink = (r - g > 12) & (b > g - 14) & (r > 85)
    # (light and grey as the blocks, but a bit too small to be one)
    light = ((r + g + b) / 3 > 100) & (np.maximum(np.maximum(r, g), b) - np.minimum(np.minimum(r, g), b) < 34)
    names, n = ndimage.label(ndimage.binary_opening(light, iterations=1))
    size = np.bincount(names.ravel(), minlength=n + 1)
    small = (size > 25) & (size < 0.12 * PX * PX)
    small[0] = False
    odd = ndimage.binary_opening(pink, iterations=1) | small[names]
    odd = ndimage.binary_dilation(odd, iterations=5)
    # (each litter pixel the one as far the other way over its nearest clean one)
    clean = ndimage.distance_transform_edt(odd, return_distances=False, return_indices=True)
    y, x = np.mgrid[:a.shape[0], :a.shape[1]]
    sy = np.clip(2 * clean[0] - y, 0, a.shape[0] - 1)
    sx = np.clip(2 * clean[1] - x, 0, a.shape[1] - 1)
    bad = odd[sy, sx]
    sy, sx = np.where(bad, clean[0], sy), np.where(bad, clean[1], sx)
    share = ndimage.gaussian_filter(odd.astype(np.float32), 2)[..., None]
    return a * (1 - share) + a[sy, sx] * share


def seam(cost):
    """The way down a strip (rows, columns) that costs least: its column in each row."""
    c = cost.copy()
    for j in range(1, len(c)):
        c[j] += ndimage.minimum_filter1d(c[j - 1], 3, mode="nearest")
    at = [int(c[-1].argmin())]
    for j in range(len(c) - 2, -1, -1):
        a = max(at[-1] - 1, 0)
        at.append(a + int(c[j, a:at[-1] + 2].argmin()))
    return np.array(at[::-1])


def joined(a, b, wide):
    """Two pictures side by side, the last `wide` columns of one over the first of the other, cut where they differ least."""
    p, q = a[:, -wide:], b[:, :wide]
    cut = seam(((ndimage.gaussian_filter(p - q, (2, 2, 0))) ** 2).sum(-1))
    t = np.clip((np.arange(wide)[None] - cut[:, None]) / 3 + 0.5, 0, 1)[..., None]
    return np.concatenate([a[:, :-wide], p * (1 - t) + q * t, b[:, wide:]], 1)


def stood(a):
    """A picture with its columns as rows, and back."""
    return a.transpose(1, 0, 2)


def pavers(a, has, start, row, rows=ROWS, round_too=False):
    """The pavers' part of the picture: the columns of blocks side by side, going round, `rows` rows of holes high (round_too:
    going round that way too)."""
    lap = PX // 3
    over = int(round(2 * row)) if round_too else 0
    high = int(round(rows * row)) + over
    even = int(-start[1]) % 2
    cols = []
    for from_, mirrored, turned in COLUMNS:
        x0 = int(round((from_ - start[0]) * PX)) - lap // 2
        x1 = x0 + 2 * PX + lap
        ok = has[:, x0:x1].all(1)
        if from_ < 0:
            ok[:int((UPPER - start[1]) * row)] = False
        ys = np.nonzero(ok)[0]
        # (whole pairs of rows of it, from an even one)
        j0 = int(np.ceil(ys[0] / row))
        j0 += (j0 - even) % 2
        j1 = int(np.floor(ys[-1] / row))
        j1 -= (j1 - j0) % 2
        c = a[int(round(j0 * row)):int(round(j1 * row)), x0:x1]
        if mirrored:
            c = c[:, ::-1]
        if turned:
            c = c[::-1]
        # (too short: on, from its other end)
        two = int(round(2 * row))
        part = c
        while len(c) < high + 2:
            c = stood(joined(stood(c), stood(part), two))
        cols.append(c[:high])
    out = cols[0]
    for c in cols[1:]:
        out = joined(out, c, lap)
    # (going round: its last columns over its first, and so its last rows)
    out = joined(out[:, -lap:], out, lap)[:, :-lap]
    return stood(joined(stood(out[-over:]), stood(out), over))[:-over] if over else out


def sized(a, wide, high):
    return np.asarray(Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).resize((wide, high), Image.LANCZOS), np.float32)


def bumps_of(top):
    """The pavers' bumps from their picture: the blocks' tops, the holes' earth under them, the grass up out of it."""
    lit = light_of(top)
    fine = np.clip((lit - ndimage.gaussian_filter(lit, 6)) / 60, -1, 1)
    grass = ndimage.gaussian_filter(np.clip((top[..., 1] - top[..., 2] - 25) / 25, 0, 1), 3)
    up = ndimage.gaussian_filter(np.clip((blockness(top) - 0.25) / 0.4, 0, 1), 2)
    height = DEEP * np.maximum(up, 0.75 * grass) + 0.0012 * fine * (1 + 2 * grass)
    return normals(height, TILE / SIZE) * 127.5 + 127.5


def normals(h, m):
    """A height's normals (OpenGL's), going round along it, m metres a pixel."""
    dx = (np.roll(h, -1, 1) - np.roll(h, 1, 1)) / 2 / m
    dy = np.gradient(h, axis=0) / m
    n = np.stack([-dx * 0.6, dy * 0.6, np.ones_like(h)], -1)
    return n / np.linalg.norm(n, axis=-1, keepdims=True)


def main(library, tracks):
    a = np.asarray(ImageOps.exif_transpose(Image.open(PHOTO)).convert("RGB"), np.float32)
    solid = blockness(a)
    a, has, start, row = straightened(a, holes_of(solid))
    a = cleaned(a)
    # the light evened by the blocks' own, and brought to their colour
    share = np.clip((blockness(a) - 0.6) / 0.3, 0, 1) * has
    wide = [ndimage.gaussian_filter(c * share, 1.5 * PX) for c in np.moveaxis(a, -1, 0)]
    under = ndimage.gaussian_filter(share.astype(np.float32), 1.5 * PX)
    a = a * CONCRETE / np.maximum(np.stack(wide, -1) / np.maximum(under, 1e-3)[..., None], 40)
    top = pavers(a, has, start, row)
    whole = int(round(SIZE * (TILE - EDGE) / TILE))
    top = sized(top, SIZE, whole)
    colour = np.asarray(Image.open(os.path.join(library, "KerbPavers.png")).convert("RGB"), np.float32).copy()
    bumps = np.asarray(Image.open(os.path.join(library, "KerbPavers_nm.png")).convert("RGB"), np.float32).copy()
    colour[:whole] = top
    bumps[:whole - 2] = bumps_of(top)[:whole - 2]
    for track in [ROOT, *tracks]:
        to = os.path.join(track, "source", "textures")
        for name, p in (("KerbPavers.png", colour), ("KerbPavers_nm.png", bumps)):
            Image.fromarray(np.clip(p + 0.5, 0, 255).astype(np.uint8)).save(os.path.join(to, name))
        print("KerbPavers.png, KerbPavers_nm.png in", os.path.normpath(to))
    # the pavers alone, as many whole rows as the picture's metres hold
    field = sized(pavers(a, has, start, row, 2 * int(round(ROWS * TILE / (TILE - EDGE) / 2)), True), SIZE, SIZE)
    for name, p in (("GrassPavers.png", field), ("GrassPavers_nm.png", bumps_of(field))):
        Image.fromarray(np.clip(p + 0.5, 0, 255).astype(np.uint8)).save(os.path.join(ROOT, "source", "textures", name))
    print("GrassPavers.png, GrassPavers_nm.png here")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2:])
