"""The track's asphalt over 20 m, made from a 5 m scan of plain asphalt and drawn cracks.

Laid every 5 m, the scan's cracks, stains and tyre marks came back three times a second from a kart. This lays the scan
in patches a couple of metres wide, each from its own place in it and turned its own way, over a square that repeats
every 20 m, its stains and tyre marks evened out (the track's rubber is laid apart). Over it, the real track's cracks, as
its videos show them (tools/reference/video: 6 May 2025 at 6:40, 12 April 2022 at 2:00): metres long, jagged, branching,
thin, on an even neutral grey about a quarter as bright as the white lines. The colour, the bumps and the shine are cut
the same way, so they agree.

    python tools/asphalt.py [1024]     writes source/textures/asphalt_wide*.png from scan_tarmac_light*.png there; given
                                       a size, only the colour, that many pixels a side, in build/ to look at

materials.json's Tarmac Dark names them, 20 m a picture. Run it again only to change them.
"""
import os
import sys

import numpy as np
from PIL import Image, ImageDraw

HERE = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "source", "textures")
Image.MAX_IMAGE_PIXELS = None
SCAN, WIDE = 5.0, 20.0         # metres a side: the scan's picture, the one made of it
CELLS = 10                     # patches along a side: one about every 2 m
SHARP = 10                     # how hard a patch's edge is (its weight's power): a crack is cut, not seen through
EVEN = (0.018, 0.95)           # what is wider than so many metres is taken out, this much of it: the stains, the tyre marks
MOTTLE = ((0.9, 1.1), (0.25, 1.2))      # the soft unevenness drawn in their place: how wide (metres), how many shades
TONE = np.float32([80, 78.5, 77])       # the asphalt's colour: the videos', against their white lines
GRAIN = 13.0                   # how much its stones vary round it
CRACKS = 15                    # long cracks in the square
DEEP = 0.5                     # how much of the light a crack takes
SEED = 2912


def picture(name):
    return np.asarray(Image.open(os.path.join(HERE, name)))


def mean_of(a):
    """Each channel's mean (summed in doubles: in floats, millions of pixels drift it by several shades)."""
    return a.mean((0, 1), dtype=np.float64).astype(np.float32)


def blurred(a, sigma):
    """A picture that repeats, blurred (sigma in its pixels), each of its channels."""
    f = np.fft.rfft2(a, axes=(0, 1))
    y = np.fft.fftfreq(a.shape[0])[:, None]
    x = np.fft.rfftfreq(a.shape[1])[None, :]
    g = np.exp(-2 * (np.pi * sigma) ** 2 * (x * x + y * y))
    return np.fft.irfft2(f * g[..., None], s=a.shape[:2], axes=(0, 1)).astype(np.float32)


def evened(a):
    """A scan with its stains and its tyre marks gone: its stones alone."""
    metres, share = EVEN
    wide = blurred(a, metres / SCAN * a.shape[0])
    return a - share * (wide - mean_of(wide))


def mottled(size):
    """The soft unevenness over the square, in shades round 0."""
    r = np.random.default_rng(SEED + 3)
    n = 512
    a = np.zeros((n, n, 1), np.float32)
    for metres, shades in MOTTLE:
        b = blurred(r.normal(size=(n, n, 1)).astype(np.float32), metres / WIDE * n)
        a += (b - b.mean()) / b.std() * shades
    at = (np.arange(size) + 0.5) / size
    return sample(a, at[:, None], at[None, :])


def crack(r, at, way, length, width):
    """A crack's pieces from a point (metres), the way it starts, how long: jagged, turning a little as it goes, its side
    branches shorter and thinner. Each (its points, its width in metres)."""
    points, out, gone, straight = [at], [], 0.0, way
    while gone < length:
        step = r.uniform(0.04, 0.16)
        straight += r.normal(0, 0.1)
        turn = straight + r.normal(0, 0.55)
        at = at + step * np.array([np.sin(turn), np.cos(turn)])
        points.append(at)
        gone += step
        if width > 0.0035 and r.random() < step / 0.75:
            side = straight + r.choice([-1, 1]) * r.uniform(0.6, 1.5)
            out += crack(r, at, side, r.uniform(0.2, 0.5) * min(length, 3.5), width * r.uniform(0.5, 0.75))
    return [(np.array(points), width), *out]


def cracks(size):
    """The cracks over the square, size pixels a side: 0 none, 1 in the middle of one."""
    r = np.random.default_rng(SEED + 2)
    k = 2                                              # (drawn bigger, for smooth edges)
    im = Image.new("L", (size * k, size * k))
    d = ImageDraw.Draw(im)
    px = size * k / WIDE
    side = int(np.ceil(np.sqrt(CRACKS)))
    cells = [(i, j) for i in range(side) for j in range(side)][:CRACKS]
    for i, j in cells:                                 # (spread over it: none a landmark alone)
        at = (np.array([i, j]) + r.uniform(0.1, 0.9, 2)) * WIDE / side
        for points, width in crack(r, at, r.uniform(0, 2 * np.pi), r.uniform(2.5, 6.5), r.uniform(0.005, 0.009)):
            n = len(points) - 1
            for s in range(n):
                # (thinner to its end, and here and there)
                w = width * (1 - 0.6 * s / n) * r.uniform(0.6, 1.25) * px
                for dy in (-WIDE, 0, WIDE):
                    for dx in (-WIDE, 0, WIDE):
                        a, b = (points[s] + (dy, dx)) * px, (points[s + 1] + (dy, dx)) * px
                        if max(a.max(), b.max()) < 0 or min(a[0], b[0]) > size * k or min(a[1], b[1]) > size * k:
                            continue
                        d.line([a[1], a[0], b[1], b[0]], fill=int(255 * min(1, w / 2)), width=max(1, round(w)))
    a = np.asarray(im, np.float32).reshape(size, k, size, k).mean((1, 3))[..., None] / 255
    return a


def patches():
    """Where each patch is (in cells, jittered), where in the scan it is cut from (of its side) and how it is turned."""
    r = np.random.default_rng(SEED)
    at = np.stack(np.meshgrid(np.arange(CELLS), np.arange(CELLS), indexing="ij"), -1) + r.uniform(0.15, 0.85, (CELLS, CELLS, 2))
    return at, r.uniform(0, 1, (CELLS, CELLS, 2)), r.uniform(0, 2 * np.pi, (CELLS, CELLS))


def sample(a, v, u):
    """The scan at v, u (of its side, repeating), between its pixels."""
    n = a.shape[0]
    y, x = v * n - 0.5, u * n - 0.5
    y0, x0 = np.floor(y).astype(np.int64), np.floor(x).astype(np.int64)
    fy, fx = (y - y0).astype(np.float32)[..., None], (x - x0).astype(np.float32)[..., None]
    y0, x0 = y0 % n, x0 % n
    y1, x1 = (y0 + 1) % n, (x0 + 1) % n
    return (a[y0, x0] * (1 - fx) + a[y0, x1] * fx) * (1 - fy) + (a[y1, x0] * (1 - fx) + a[y1, x1] * fx) * fy


def halved(a, size):
    """The scan at the size it is seen at, each pixel the mean of those it covers."""
    k = max(1, a.shape[0] // size)
    n = a.shape[0] // k
    return a[: n * k, : n * k].reshape(n, k, n, k, -1).mean((1, 3)).astype(np.float32)


def laid(a, size, bumps=False):
    """A scan (metres SCAN a side) laid in the patches over WIDE metres, size pixels a side; bumps: its first two
    channels a slope along u and v (-1..1), turned with its patch."""
    a = halved(a, round(size * SCAN / WIDE))
    at, cut, turn = patches()
    out = np.zeros((size, size, a.shape[2]), np.float32)
    total = np.zeros((size, size, 1), np.float32)
    mean = mean_of(a)
    power = np.zeros((size, size, 1), np.float32)
    cell = WIDE / CELLS
    reach = 1.45                                       # cells from its middle a patch reaches
    # (each patch's edge wanders, so no crack stops along a straight line)
    r = np.random.default_rng(SEED + 1)
    rough = blurred(r.normal(size=(size // 8, size // 8, 1)).astype(np.float32), 0.12 / WIDE * (size // 8))
    rough = np.repeat(np.repeat(rough / rough.std(), 8, 0), 8, 1) * 0.1
    for i in range(CELLS):
        for j in range(CELLS):
            lo = np.floor((at[i, j] - reach) / CELLS * size).astype(int)
            n = int(np.ceil(2 * reach / CELLS * size)) + 1
            rows, cols = np.arange(lo[0], lo[0] + n), np.arange(lo[1], lo[1] + n)
            dy = ((rows + 0.5) / size * CELLS - at[i, j, 0])[:, None]
            dx = ((cols + 0.5) / size * CELLS - at[i, j, 1])[None, :]
            where = np.ix_(rows % size, cols % size)
            far = np.hypot(dy, dx).astype(np.float32)[..., None] / reach + rough[where]
            w = np.clip(1 - far, 0, 1) ** SHARP
            c, s = np.cos(turn[i, j]), np.sin(turn[i, j])
            v = (cut[i, j, 0] + (dy * c + dx * s) * cell / SCAN)
            u = (cut[i, j, 1] + (dx * c - dy * s) * cell / SCAN)
            p = sample(a, v, u) - mean
            if bumps:
                # (the slope seen from the wide picture's axes: turned back)
                p[..., :2] = np.stack([p[..., 0] * c + p[..., 1] * s, p[..., 1] * c - p[..., 0] * s], -1)
            out[where] += p * w
            total[where] += w
            power[where] += w * w
    if total.min() <= 0:
        raise SystemExit("the patches leave a hole: raise reach")
    # (where patches meet, their mix is flatter than either: its contrast given back)
    return out / np.sqrt(power) + mean


def write(name, a):
    Image.fromarray(np.clip(a + 0.5, 0, 255).astype(np.uint8).squeeze()).save(os.path.join(HERE, name), optimize=True)
    print("wrote", name, a.shape)


def coloured(size):
    """The asphalt's colour, size pixels a side."""
    a = laid(evened(picture("scan_tarmac_light.png")[..., :3].astype(np.float32).mean(2, keepdims=True)), size)
    a = (a - mean_of(a)) / a.std(dtype=np.float64) * GRAIN + mottled(size)
    line = cracks(size)
    worn = blurred(line, 0.012 / WIDE * size)          # (its edges crumbled and dirty, a hand wide)
    return (TONE + a) * (1 - np.clip(DEEP * line + 0.9 * worn, 0, 0.72))


def main():
    if len(sys.argv) > 1:
        size = int(sys.argv[1])
        write(os.path.join("..", "..", "build", "asphalt_wide_look.png"), coloured(size))
        return
    write("asphalt_wide.png", coloured(8192))
    line = cracks(4096)
    nm = picture("scan_tarmac_light_nm.png").astype(np.float32)
    slopes = laid((nm[..., :2] - 127.5) / 127.5, 4096, bumps=True)
    # (a crack's sides lean into it)
    down = blurred(line, 1.0)
    lean = np.concatenate([np.roll(down, -1, 1) - np.roll(down, 1, 1), np.roll(down, 1, 0) - np.roll(down, -1, 0)], 2)
    slopes = np.clip(slopes + 0.5 * lean, -0.8, 0.8)
    up = np.sqrt(np.clip(1 - (slopes**2).sum(2, keepdims=True), 0, 1))
    write("asphalt_wide_nm.png", np.concatenate([slopes, up, np.ones_like(up)], 2) * 127.5 + 127.5)
    write("asphalt_wide_maps.png", laid(evened(picture("scan_tarmac_light_maps.png").astype(np.float32)), 4096) * (1 - 0.6 * line))
    rough = laid(evened(picture("scan_tarmac_light_rough.png").astype(np.float32)[..., None]), 4096)
    write("asphalt_wide_rough.png", rough + (250 - rough) * 0.7 * line)


if __name__ == "__main__":
    main()
