"""Motion review probe (read-only): global image shift frame to frame (phase correlation on a band of the frame),
to see whether a pan / tilt / push is smooth: prints dx, dy in pixels of the 360x640 preview per frame.

    $BPY -m tools.check_twentyminutes_review_motion_flow A B [y0 y1]   (frames A..B, rows y0..y1 of 640)
"""
import sys

import numpy as np
from PIL import Image

SRC = "out/preview/twentyminutes/360x640_8spp/f_%04d.png"


def load(f, y0, y1):
    return np.asarray(Image.open(SRC % f).convert("L"), dtype=np.float32)[y0:y1]


def shift(a, b):
    w = np.hanning(a.shape[0])[:, None] * np.hanning(a.shape[1])[None, :]
    A = np.fft.fft2((a - a.mean()) * w)
    B = np.fft.fft2((b - b.mean()) * w)
    R = A * np.conj(B)
    R /= np.abs(R) + 1e-9
    r = np.fft.ifft2(R).real
    iy, ix = np.unravel_index(int(r.argmax()), r.shape)
    # sub-pixel by parabola
    def sub(i, n, axis):
        l = r[(iy - 1) % r.shape[0], ix] if axis == 0 else r[iy, (ix - 1) % r.shape[1]]
        c = r[iy, ix]
        h = r[(iy + 1) % r.shape[0], ix] if axis == 0 else r[iy, (ix + 1) % r.shape[1]]
        d = (l - h) / (2 * (l - 2 * c + h)) if (l - 2 * c + h) != 0 else 0
        v = i + d
        return v - n if v > n / 2 else v
    return sub(ix, r.shape[1], 1), sub(iy, r.shape[0], 0)


def main():
    a, b = int(sys.argv[1]), int(sys.argv[2])
    y0, y1 = (int(sys.argv[3]), int(sys.argv[4])) if len(sys.argv) > 4 else (0, 640)
    prev = load(a, y0, y1)
    out = []
    for f in range(a + 1, b + 1):
        cur = load(f, y0, y1)
        dx, dy = shift(prev, cur)
        out.append("%d:%+.1f,%+.1f" % (f, -dx, -dy))
        prev = cur
    print(" ".join(out))


if __name__ == "__main__":
    main()
