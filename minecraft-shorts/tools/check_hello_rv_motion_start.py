"""Probe (review only): is the picture moving from a shot's first frame? Prints mean |f0 - f0+k|
for k = 1, 2, 4, 8 (grain alone stays flat as k grows, motion grows) and the same at the end
(last-k vs last)."""
import numpy as np
from PIL import Image
SRC = "out/preview/hello/360x640_8spp/f_%04d.png"
def g(f):
    return np.asarray(Image.open(SRC % f).convert("L").resize((180, 320), Image.BOX), dtype=np.float32)
shots = [("sq01",1,50),("dn02",51,100),("in03",101,124),("dg04",150,163),("dg05",194,234),("me06",235,307),
 ("me07",308,356),("me08",357,404),("sq09",405,449),("sq10",450,500),("sq11",501,537),("me12",538,591),
 ("me13",592,630),("me14",631,683),("dg15a",684,703),("dg15b",704,715),("dg15c",716,741),("in16",742,781),
 ("in17",782,826),("dn18",827,888),("dn19",889,940),("dg20",941,1016),("dg21",1017,1088),("dg22",1089,1165),("dg23",1166,1220)]
for n, a, b in shots:
    A = g(a)
    st = " ".join("k%d %.2f" % (k, np.abs(A - g(a + k)).mean()) for k in (1, 2, 4, 8) if a + k <= b)
    e = b if n != "dg23" else 1214
    B = g(e)
    en = " ".join("k%d %.2f" % (k, np.abs(B - g(e - k)).mean()) for k in (1, 2, 4, 8))
    print("%-6s start %s | end %s" % (n, st, en))
