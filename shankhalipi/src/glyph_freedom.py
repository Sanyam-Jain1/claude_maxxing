"""How many Brahmi letters can one ornate sign be read as, under Mukherjee's stated rules?

Mukherjee (JAIH 15, 1985: 29-30; DSS 1983: 27-28) lets the reader
  * rotate a letter 45-90 degrees either way from its normal position,
  * discard strokes as ornament "having no organic link with the characters",
  * compare against Brahmi of whichever region and period fits.
This script turns the first two rules into a matcher and measures the result.

Matcher.  A candidate letter L "fits" an observed sign O if some rotation in
[-90, +90] degrees, scale in [0.8, 1.25] and translation puts every stroke of L
close to a stroke of O: the mean directed chamfer distance from L's skeleton
to O's skeleton is at most tau.  Strokes of O that L does not use are free
(the ornament rule).

Calibration.  tau is the 95th percentile of the score of the TRUE letter on
honest variants (random rotation in the allowed range, scale, smooth elastic
distortion, stroke-width change).  That is the tolerance a reader must allow
to read real letters 95% of the time under these rules; it is not tuned to
make ambiguity large.

Letterforms come from Noto Sans Brahmi (Ashokan-style).  Mukherjee allows any
period's Brahmi, so a single letter set gives FEWER shapes than he can draw
on: the ambiguity measured here is a lower bound.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy import ndimage
from scipy.signal import fftconvolve
from skimage.morphology import skeletonize

N = 96           # canvas
BOX = 44         # glyph is scaled to fit a BOX x BOX square

# consonants KA..HA and initial vowels A, I, U, E, O (Unicode Brahmi block)
CONS = ["k", "K", "g", "G", "N", "c", "C", "j", "J", "Y", "tt", "TT", "dd", "DD", "nn",
        "t", "T", "d", "D", "n", "p", "P", "b", "B", "m", "y", "r", "l", "v", "S", "SS", "s", "h"]
CODEPOINTS = list(range(0x11013, 0x11034))
VOW = ["a", "i", "u", "e", "o"]
VOW_CP = [0x11005, 0x11007, 0x11009, 0x1100F, 0x11011]
LABELS = CONS + ["#" + v for v in VOW]
CPS = CODEPOINTS + VOW_CP
assert len(CONS) == len(CODEPOINTS)


def render(cp: int, font: ImageFont.FreeTypeFont, width: int = 0) -> np.ndarray:
    im = Image.new("L", (400, 400), 0)
    d = ImageDraw.Draw(im)
    d.text((100, 100), chr(cp), font=font, fill=255)
    a = np.array(im) > 127
    ys, xs = np.nonzero(a)
    a = a[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
    h, w = a.shape
    s = BOX / max(h, w)
    img = Image.fromarray((a * 255).astype(np.uint8)).resize((max(1, round(w * s)), max(1, round(h * s))), Image.BILINEAR)
    out = np.zeros((N, N), bool)
    b = np.array(img) > 127
    y0, x0 = (N - b.shape[0]) // 2, (N - b.shape[1]) // 2
    out[y0:y0 + b.shape[0], x0:x0 + b.shape[1]] = b
    if width:
        out = ndimage.binary_dilation(out, iterations=width) if width > 0 else ndimage.binary_erosion(out, iterations=-width) | skeletonize(out)
    return out


def skel(a: np.ndarray) -> np.ndarray:
    return skeletonize(a)


def transform(a: np.ndarray, theta: float, scale: float) -> np.ndarray:
    """Rotate/scale a binary image about the canvas centre (nearest neighbour, thin-safe)."""
    c = (N - 1) / 2
    t = np.deg2rad(theta)
    R = np.array([[np.cos(t), -np.sin(t)], [np.sin(t), np.cos(t)]]) / scale
    off = np.array([c, c]) - R @ np.array([c, c])
    f = ndimage.affine_transform(a.astype(float), R, offset=off, order=1, mode="constant")
    return f > 0.3


def elastic(a: np.ndarray, rng: np.random.Generator, amp: float, sigma: float = 10) -> np.ndarray:
    dy = ndimage.gaussian_filter(rng.normal(size=a.shape), sigma)
    dx = ndimage.gaussian_filter(rng.normal(size=a.shape), sigma)
    dy *= amp / (np.abs(dy).max() + 1e-9)
    dx *= amp / (np.abs(dx).max() + 1e-9)
    yy, xx = np.meshgrid(np.arange(N), np.arange(N), indexing="ij")
    f = ndimage.map_coordinates(a.astype(float), [yy + dy, xx + dx], order=1)
    return f > 0.3


def bezier_stroke(rng: np.random.Generator, centre=(N / 2, N / 2), span=BOX) -> np.ndarray:
    """A random curved flourish (cubic Bezier, often looping) anchored near the glyph."""
    p0 = np.array(centre) + rng.uniform(-span / 2, span / 2, 2)
    pts = [p0]
    for _ in range(3):
        pts.append(pts[-1] + rng.normal(0, span / 2.2, 2))
    P = np.array(pts)
    tt = np.linspace(0, 1, 200)[:, None]
    B = ((1 - tt) ** 3) * P[0] + 3 * ((1 - tt) ** 2) * tt * P[1] + 3 * (1 - tt) * tt ** 2 * P[2] + tt ** 3 * P[3]
    out = np.zeros((N, N), bool)
    B = np.clip(np.round(B).astype(int), 0, N - 1)
    out[B[:, 0], B[:, 1]] = True
    return ndimage.binary_dilation(out, iterations=1)


class Matcher:
    """Batched pose search: every (letter, rotation, scale) is a precomputed kernel and
    all translations are scored at once by FFT correlation.

    forward(t)  = mean over candidate-skeleton pixels of dist-to-observed-skeleton
    reverse(t)  = mean over observed-skeleton pixels of dist-to-candidate-skeleton
    literal reader: score = forward          (extra strokes are free ornament)
    strict reader:  score = (forward + reverse) / 2   (every stroke must be explained)
    """
    CAP = 20.0
    SHIFT = 20

    def __init__(self, font_path: str, thetas=np.arange(-90, 91, 15), scales=(0.8, 0.95, 1.1, 1.25)):
        font = ImageFont.truetype(font_path, 160)
        self.glyphs = [render(cp, font) for cp in CPS]
        self.thetas, self.scales = thetas, scales
        S, D, owner = [], [], []
        for gi, g in enumerate(self.glyphs):
            for th in thetas:
                for sc in scales:
                    s = skel(transform(g, th, sc))
                    if not s.any():
                        continue
                    S.append(s.astype(np.float32))
                    D.append(np.minimum(ndimage.distance_transform_edt(~s), self.CAP).astype(np.float32))
                    owner.append(gi)
        S, D = np.array(S), np.array(D)
        self.nS = S.sum(axis=(1, 2))
        self.FS = np.conj(np.fft.rfft2(S))
        self.FD = np.conj(np.fft.rfft2(D))
        self.owner = np.array(owner)
        sh = np.r_[0:self.SHIFT + 1, N - self.SHIFT:N]
        self.win = np.ix_(sh, sh)

    def scores(self, obs: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
        so = skel(obs)
        DO = np.minimum(ndimage.distance_transform_edt(~so), self.CAP).astype(np.float32)
        nO = max(1, so.sum())
        fwd = np.fft.irfft2(np.fft.rfft2(DO)[None] * self.FS, s=(N, N))
        rev = np.fft.irfft2(np.fft.rfft2(so.astype(np.float32))[None] * self.FD, s=(N, N))
        fwd = fwd[:, self.win[0], self.win[1]] / self.nS[:, None, None]
        rev = rev[:, self.win[0], self.win[1]] / nO
        lit = fwd.reshape(len(fwd), -1).min(1)
        sym = (0.5 * (fwd + rev)).reshape(len(fwd), -1).min(1)
        L = len(self.glyphs)
        out_l, out_s = np.full(L, np.inf), np.full(L, np.inf)
        np.minimum.at(out_l, self.owner, lit)
        np.minimum.at(out_s, self.owner, sym)
        return out_l, out_s


def honest_variant(m: Matcher, i: int, rng: np.random.Generator) -> np.ndarray:
    g = m.glyphs[i]
    g = transform(g, rng.uniform(-90, 90), rng.uniform(0.85, 1.15))
    g = elastic(g, rng, amp=rng.uniform(1.5, 4.0))
    w = rng.integers(-1, 3)
    if w > 0:
        g = ndimage.binary_dilation(g, iterations=int(w))
    return g


def ornate_variant(m: Matcher, i: int, k: int, rng: np.random.Generator) -> np.ndarray:
    g = honest_variant(m, i, rng)
    for _ in range(k):
        g = g | bezier_stroke(rng)
    return g


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--font", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--n-cal", type=int, default=6, help="honest variants per letter for calibration")
    ap.add_argument("--n-orn", type=int, default=4, help="ornate variants per letter per k")
    ap.add_argument("--seed", type=int, default=0)
    a = ap.parse_args()
    rng = np.random.default_rng(a.seed)
    m = Matcher(a.font)
    L = len(m.glyphs)
    cal = []           # (true index, scores vector)
    for i in range(L):
        for _ in range(a.n_cal):
            l, st = m.scores(honest_variant(m, i, rng))
            cal.append((i, l.tolist(), st.tolist()))
        print("cal", i, file=sys.stderr)
    orn = []
    for k in (0, 1, 2, 3):
        for i in range(L):
            for _ in range(a.n_orn):
                l, st = m.scores(ornate_variant(m, i, k, rng))
                orn.append((k, i, l.tolist(), st.tolist()))
        print("orn k", k, file=sys.stderr)
    json.dump(dict(labels=LABELS, cal=cal, orn=orn), open(a.out, "w"))


if __name__ == "__main__":
    main()
