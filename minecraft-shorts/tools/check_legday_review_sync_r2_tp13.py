"""Review probe (sound lens, Leg Day, round 2): in tp13 (encoded music preview, 1080x1920) the slime-green face of the
twelfth sticky piston against the caption: per frame the green face's box (G > R+25, G > B+25, G > 110) and the
caption glyphs' top (white pixels, all channels > 235, inside the caption band 60-74 %).

    $BPY -m tools.check_legday_review_sync_r2_tp13   -> out/test/check_legday_review_sync_r2/tp13.json
"""
import json
import os
import subprocess

import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MP4 = os.path.join(ROOT, "out", "preview", "music", "legday_360x640_8spp_music.mp4")


def main():
    frames = list(range(576, 606))
    sel = "+".join("eq(n\\,%d)" % (f - 1) for f in frames)
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", MP4, "-vf", "select='%s'" % sel, "-vsync", "0", "-f", "rawvideo",
                          "-pix_fmt", "rgb24", "-"], capture_output=True, check=True).stdout
    n = 1080 * 1920 * 3
    rows = []
    for f, i in zip(frames, range(0, len(raw), n)):
        a = np.frombuffer(raw[i:i + n], dtype=np.uint8).reshape(1920, 1080, 3).astype(np.int16)
        R, G, B = a[..., 0], a[..., 1], a[..., 2]
        g = (G > R + 25) & (G > B + 25) & (G > 110)
        g[:900] = False                      # the grass on the horizon is above y 900
        white = (R > 235) & (G > 235) & (B > 235)
        white[:int(0.60 * 1920)] = False
        white[int(0.74 * 1920):] = False
        ys, xs = np.nonzero(g)
        wy, wx = np.nonzero(white)
        r = {"frame": f, "green_px": int(g.sum())}
        if len(ys):
            r.update(green_y=[round(100 * ys.min() / 1920, 1), round(100 * ys.max() / 1920, 1)],
                     green_x=[round(100 * xs.min() / 1080, 1), round(100 * xs.max() / 1080, 1)])
        if len(wy):
            r.update(caption_top=round(100 * wy.min() / 1920, 1), caption_x=[round(100 * wx.min() / 1080, 1),
                                                                            round(100 * wx.max() / 1080, 1)])
        rows.append(r)
        print(r)
    dst = os.path.join(ROOT, "out", "test", "check_legday_review_sync_r2", "tp13.json")
    json.dump(rows, open(dst, "w"), indent=1)
    print("->", dst)


if __name__ == "__main__":
    main()
