"""Original abstract backdrops for the glass variants: a fan of folded, frosted light sheets.
usage: python tools/aurora.py [out_dir]   (default: images/; needs numpy, scipy and Pillow)"""
import sys, os
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter

W, H, SS = 2560, 1440, 2
w, h = W // SS, H // SS
yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
X, Y = xx / w, yy / h
hexc = lambda s: np.array([int(s[i:i+2], 16) for i in (1, 3, 5)], np.float32) / 255
lin = lambda c: np.where(c <= .04045, c / 12.92, ((c + .055) / 1.055) ** 2.4)
def srgb(c): c = np.clip(c, 0, 1); return np.where(c <= .0031308, c * 12.92, 1.055 * c ** (1 / 2.4) - .055)
smooth = lambda t: t * t * (3 - 2 * t)

def ramp(stops, t):
    t = np.clip(t, 0, 1); xs = [s for s, _ in stops]; cs = np.stack([lin(hexc(c)) for _, c in stops])
    return np.stack([np.interp(t, xs, cs[:, i]) for i in range(3)], -1)

def fan(steps=(0, .13, .29, .42, .60, .76, 1)):
    """curves that start bundled at the lower left and open out, unevenly, to the right"""
    for i, t in enumerate(steps):
        left, right = .60 + .33 * t, .17 + .98 * t ** 1.12
        s = smooth(np.clip(X * 1.02, 0, 1))
        yield t, left + (right - left) * s - (.13 - .05 * t) * np.sin(np.pi * np.clip(X * .92 + .04, 0, 1)) + .020 * np.sin(2 * np.pi * (1.1 * X + .83 * t + .07 * i))

def finish(img, blur, grain, seed):
    img = np.stack([gaussian_filter(img[..., i], blur / SS) for i in range(3)], -1)
    out = srgb(img)
    big = np.stack([np.asarray(Image.fromarray(out[..., i].astype(np.float32)).resize((W, H), Image.BICUBIC)) for i in range(3)], -1)
    n = np.random.default_rng(seed).normal(0, grain / 255, (H, W, 1)).astype(np.float32)      # grain stops banding under the glass
    return Image.fromarray((np.clip(big + n, 0, 1) * 255 + .5).astype(np.uint8))

def masks(c, t, fall):
    d = Y - c
    inside = (1 / (1 + np.exp(-np.clip(d / .0045, -40, 40))))[..., None]
    glow = np.exp(-np.clip(d, 0, None) / (fall * (.8 + .7 * t)))[..., None]
    edge = np.exp(-(d / .0055) ** 2)[..., None]
    shade = np.exp(-np.clip(-d, 0, None) / .045)[..., None] * (1 - inside)
    return inside, glow, edge, shade

def night(bg, stops):
    v = Y[..., None]; img = lin(hexc(bg[0])) * (1 - v) + lin(hexc(bg[1])) * v
    for t, c in fan():
        inside, glow, edge, shade = masks(c, t, .105)
        hue = ramp(stops, X * .62 + t * .38)
        along = (.44 + .86 * np.exp(-((X - (.30 + .42 * t)) / .40) ** 2))[..., None]
        img = img * (1 - .55 * shade)                                            # contact shadow above each fold
        body = hue * (.10 + 1.18 * glow) * along
        img = img * (1 - inside) + body * inside
        spec = np.exp(-((X - (.24 + .40 * t)) / .20) ** 2)[..., None]
        img = img + (hue * .55 + .022) * edge * along * (.35 + .9 * spec)          # lit rim
    fade = 1 - .55 * smooth(np.clip((Y - .72) / .34, 0, 1)) * smooth(np.clip((.55 - X) / .55, 0, 1))
    return finish(img * fade[..., None], 13, 2.4, 7)

def day(stops):
    white = np.ones(3, np.float32); img = np.ones((h, w, 3), np.float32) * lin(hexc('#fbfdff'))
    for t, c in fan():
        inside, glow, edge, shade = masks(c, t, .12)
        hue = ramp(stops, X * .62 + t * .38)
        along = (.45 + .55 * np.exp(-((X - (.34 + .40 * t)) / .46) ** 2))[..., None]
        img = img * (1 - .30 * shade * along) + hue * .30 * shade * along         # tinted, never grey
        body = white + (hue - white) * (.10 + .90 * (1 - glow)) * along
        img = img * (1 - inside) + body * inside
        img = img + (white - img) * edge * .75
    return finish(img, 14, 2.0, 8)

out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'images')
os.makedirs(out, exist_ok=True)
dark = night(('#030509', '#060a16'), [(0, '#008fd0'), (.24, '#0a6cf5'), (.56, '#2342fa'), (.82, '#4f45dc'), (1, '#6d57e6')])
light = day([(0, '#4fc3ff'), (.30, '#3d98ff'), (.60, '#6485ff'), (.85, '#9a8cff'), (1, '#c3a8ff')])
for n, im in (('dark', dark), ('light', light)):
    p = f'{out}/aurora-{n}.jpg'; im.save(p, quality=94, subsampling=0, optimize=True)
    print(n, im.size, round(os.path.getsize(p) / 1024), 'KB')
