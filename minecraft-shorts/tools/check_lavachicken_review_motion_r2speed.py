"""Motion review round 2: robust global shift per frame (coarse-to-fine phase correlation on heavily blurred frames,
search limited to +-80 px), to measure fast moves where plank / stone textures alias the plain phase correlation.

usage: python tools/check_lavachicken_review_motion_r2speed.py a b   (prints frame, dx, dy in 360x640 pixels)
"""
import sys
import numpy as np
from PIL import Image, ImageFilter

SRC = 'out/preview/lavachicken/360x640_8spp'


def load(f, blur):
    im = Image.open(f'{SRC}/f_{f:04d}.png').convert('L').filter(ImageFilter.GaussianBlur(blur))
    return np.asarray(im, np.float32)


def shift(a, b, lim=80):
    a = a - a.mean(); b = b - b.mean()
    win = np.outer(np.hanning(a.shape[0]), np.hanning(a.shape[1]))
    A = np.fft.fft2(a * win); B = np.fft.fft2(b * win)
    R = A * np.conj(B); R /= np.abs(R) + 1e-3
    r = np.fft.fftshift(np.fft.ifft2(R).real)
    cy, cx = r.shape[0] // 2, r.shape[1] // 2
    sub = r[cy - lim:cy + lim + 1, cx - lim:cx + lim + 1]
    iy, ix = np.unravel_index(np.argmax(sub), sub.shape)
    return -(ix - lim), -(iy - lim)


if __name__ == '__main__':
    a, b = int(sys.argv[1]), int(sys.argv[2])
    prev = load(a, 6)
    for f in range(a + 1, b + 1):
        cur = load(f, 6)
        dx, dy = shift(prev, cur)
        print(f, dx, dy)
        prev = cur
