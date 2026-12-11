"""Independent check (twentyminutes integrate): is frame 1 of the lead's 360x640 / 8 spp render.py preview current
(render.Stamps.status, read-only)?    $BPY -m tools.check_twentyminutes_integrate_f1"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)


def main():
    os.environ["TWENTYMINUTES_STRICT"] = "1"
    import bpy  # noqa: F401
    import render
    ses = render.Session("twentyminutes")
    ses.configure((360, 640), 8, 2, None)
    variant = render.variant_of((360, 640), 8, 1, True)
    book = render.Stamps(ses, "twentyminutes", variant)
    print(variant, "frame 1:", book.status(1))


if __name__ == "__main__":
    main()
