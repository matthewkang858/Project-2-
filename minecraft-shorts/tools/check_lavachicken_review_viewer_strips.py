"""Reviewer probe (viewer lens): contact strips from the music preview's frames.

Reads out/test/check_lavachicken_review_viewer/f/v_####.png (frame N of the
encode = v_N) and the timeline JSON, writes one sheet per shot (every Nth
frame, labelled with frame number and the word on screen) and an overview
sheet (one frame per second). Output only under
out/test/check_lavachicken_review_viewer/.

usage: python -m tools.check_lavachicken_review_viewer_strips [step] [scale]
       python -m tools.check_lavachicken_review_viewer_strips range A B step name [scale]
"""
import json
import os
import sys

from PIL import Image, ImageDraw

ROOT = 'out/test/check_lavachicken_review_viewer'
F = os.path.join(ROOT, 'f', 'v_%04d.png')


def words_at():
    tl = json.load(open(os.path.join(ROOT, 'timeline.json')))
    w = {}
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


def sheet(frames, out, allw, scale=0.5, cols=8):
    ims = []
    for f in frames:
        im = Image.open(F % f).convert('RGB')
        w, h = im.size
        im = im.resize((int(w * scale), int(h * scale)), Image.LANCZOS)
        d = ImageDraw.Draw(im)
        lab = '%d %s' % (f, word_for(allw, f))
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
    if a and a[0] == 'range':
        A, B, step, name = int(a[1]), int(a[2]), int(a[3]), a[4]
        scale = float(a[5]) if len(a) > 5 else 0.5
        frames = list(range(A, B + 1, step))
        sheet(frames, os.path.join(ROOT, 'r_%s.png' % name), allw, scale)
        return
    step = int(a[0]) if a else 4
    scale = float(a[1]) if len(a) > 1 else 0.5
    for s in tl:
        fr = list(range(s['frame_start'], s['frame_end'] + 1, step))
        if fr[-1] != s['frame_end']:
            fr.append(s['frame_end'])
        sheet(fr, os.path.join(ROOT, 's_%s.png' % s['shot']), allw, scale)
    sheet(list(range(1, 1312, 24)), os.path.join(ROOT, 'overview.png'), allw, 0.4, cols=10)


if __name__ == '__main__':
    main()
