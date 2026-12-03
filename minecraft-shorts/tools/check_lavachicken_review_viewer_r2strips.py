"""Reviewer probe (viewer lens, round 2): contact strips from the music preview.

Reads out/test/check_lavachicken_review_viewer_r2/f/v_####.png (frame N of the
encode = v_N, extracted at 360x640) and timeline.json next to it. Writes one
sheet per shot, range sheets, and an overview, only under
out/test/check_lavachicken_review_viewer_r2/.

usage: python3 -m tools.check_lavachicken_review_viewer_r2strips [step] [scale]
       python3 -m tools.check_lavachicken_review_viewer_r2strips range A B step name [scale] [cols]
       python3 -m tools.check_lavachicken_review_viewer_r2strips list name f1 f2 ... [--scale s] [--cols c]
"""
import json
import os
import sys

from PIL import Image, ImageDraw

ROOT = 'out/test/check_lavachicken_review_viewer_r2'
F = os.path.join(ROOT, 'f', 'v_%04d.png')


def words_at():
    tl = json.load(open(os.path.join(ROOT, 'timeline.json')))
    allw = []
    for s in tl:
        for word, fr in s['words']:
            allw.append((fr, word, s['shot']))
    allw.sort()
    return tl, allw


def word_for(allw, f):
    cur = ''
    for fr, word, shot in allw:
        if fr <= f:
            cur = word
        else:
            break
    return cur


def shot_for(tl, f):
    for s in tl:
        if s['frame_start'] <= f <= s['frame_end']:
            return s['shot']
    return ''


def sheet(frames, out, tl, allw, scale=0.5, cols=8, guides=False):
    ims = []
    for f in frames:
        im = Image.open(F % f).convert('RGB')
        w, h = im.size
        if guides:
            d0 = ImageDraw.Draw(im)
            for yy in (0.14, 0.60, 0.62, 0.72, 0.86):
                d0.line([(0, int(h * yy)), (w, int(h * yy))], fill=(0, 255, 255))
            for xx in (0.08, 0.82):
                d0.line([(int(w * xx), 0), (int(w * xx), h)], fill=(0, 255, 255))
        im = im.resize((int(w * scale), int(h * scale)), Image.LANCZOS)
        d = ImageDraw.Draw(im)
        lab = '%d %s %s' % (f, shot_for(tl, f)[:4], word_for(allw, f))
        d.rectangle([0, 0, im.size[0], 12], fill=(0, 0, 0))
        d.text((2, 0), lab, fill=(255, 255, 0))
        ims.append(im)
    tw, th = ims[0].size
    rows = (len(ims) + cols - 1) // cols
    S = Image.new('RGB', (cols * tw, rows * th), (40, 40, 40))
    for i, im in enumerate(ims):
        S.paste(im, ((i % cols) * tw, (i // cols) * th))
    S.save(out)
    print(out, len(frames))


def main():
    tl, allw = words_at()
    a = sys.argv[1:]
    guides = '--guides' in a
    a = [x for x in a if x != '--guides']
    if a and a[0] == 'range':
        A, B, step, name = int(a[1]), int(a[2]), int(a[3]), a[4]
        scale = float(a[5]) if len(a) > 5 else 0.5
        cols = int(a[6]) if len(a) > 6 else 8
        frames = list(range(A, B + 1, step))
        sheet(frames, os.path.join(ROOT, 'r_%s.png' % name), tl, allw, scale, cols, guides)
        return
    if a and a[0] == 'list':
        name = a[1]
        rest = a[2:]
        scale, cols = 1.0, 4
        frames = []
        i = 0
        while i < len(rest):
            if rest[i] == '--scale':
                scale = float(rest[i + 1]); i += 2; continue
            if rest[i] == '--cols':
                cols = int(rest[i + 1]); i += 2; continue
            frames.append(int(rest[i])); i += 1
        sheet(frames, os.path.join(ROOT, 'l_%s.png' % name), tl, allw, scale, cols, guides)
        return
    step = int(a[0]) if a else 4
    scale = float(a[1]) if len(a) > 1 else 0.5
    for s in tl:
        fr = list(range(s['frame_start'], s['frame_end'] + 1, step))
        if fr[-1] != s['frame_end']:
            fr.append(s['frame_end'])
        sheet(fr, os.path.join(ROOT, 's_%s.png' % s['shot']), tl, allw, scale, 8, guides)
    sheet(list(range(1, 1312, 24)), os.path.join(ROOT, 'overview.png'), tl, allw, 0.4, 10)


if __name__ == '__main__':
    main()
