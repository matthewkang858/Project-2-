"""Independent check (twentyminutes integrate): are the five sequence preview directories current for their own
shots, judged exactly as render.py judges them (render.Stamps.status)? Read-only: nothing is rendered or stamped.

    $BPY -m tools.check_twentyminutes_integrate_stale
"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)


def main():
    os.environ["TWENTYMINUTES_STRICT"] = "1"
    import bpy  # noqa: F401  (mathutils comes with bpy)
    import render

    ses = render.Session("twentyminutes")
    from films import twentyminutes_common as TC
    shots = list(ses.film.shots)
    # which sequence owns which shot (prefix of the shot name)
    seq_of_prefix = {"sq": "square", "ce": "cell", "gm": "golem", "gp": "gap", "gr": "grow"}
    total = {}
    for seq, n in TC.PREVIEW_SAMPLES.items():
        ses.configure((270, 480), n, 2, None)
        variant = render.variant_of((270, 480), n, 1, True)
        book = render.Stamps(ses, "twentyminutes", variant)
        for s in shots:
            if seq_of_prefix[s.name[:2]] != seq:
                continue
            counts = {}
            bad = []
            for f in range(s.frame_start, s.frame_end + 1):
                stt = book.status(f)
                counts[stt] = counts.get(stt, 0) + 1
                if stt != "valid":
                    bad.append(f)
            total[stt] = total.get(stt, 0)
            print("%-7s %-13s %4d-%-4d %s%s" % (variant, s.name, s.frame_start, s.frame_end,
                                                 " ".join("%s:%d" % kv for kv in sorted(counts.items())),
                                                 ("  not valid: %s" % render._ranges(bad)) if bad else ""))


if __name__ == "__main__":
    main()
