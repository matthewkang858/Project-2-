"""Independent checker: does Animal.idle on Gary before the growth change the side the burning hen tips to?"""
import sys, os, math
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
import bpy
import render
ses = render.Session("lavachicken", sky="under")
C = ses.result["context"]
ck = C.ck
y0 = ck.tip_yaw("end")
for seed in range(8):
    g = C.actor("gary", "ga%d" % (90 + seed))          # a scratch twin in this process only
    g.place(708, C.P("cooker_chick_1"), y0)
    g.idle(708, 722, seed=seed)
    yaw = g.yaw_at(723)
    (du, dv), side, head, cells = ck.tip_side(g, 723)
    print("seed %d: yaw at 723 %.2f (tip_yaw 'end' %.2f) -> tips to %s" % (seed, yaw, y0, side))
