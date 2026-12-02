"""Independent check ($TTS): what separates the approved file from ffmpeg asetrate=32400,aresample=48000 of its
source: a gain that moves in time (a loudness filter) or a different pitch / speed? -> stdout"""
import os, subprocess, sys, json
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import check_narrate_tape_sound as S
src, srs = S.read(S.SOURCE); app, sra = S.read(S.APPROVED)
for filt in ["asetrate=32400,aresample=48000", "asetrate=32400,aresample=48000:resampler=soxr",
             "asetrate=32400,aresample=48000,loudnorm", "asetrate=32400,aresample=48000,dynaudnorm"]:
    p = subprocess.run(["ffmpeg", "-v", "error", "-i", S.SOURCE, "-af", filt, "-ar", "48000", "-f", "f32le", "-"], capture_output=True)
    ff = np.frombuffer(p.stdout, "<f4").astype(float)
    n = min(len(ff), len(app))
    r = np.corrcoef(ff[:n], app[:n])[0, 1]
    print("%-50s len %d vs %d corr %.6f" % (filt, len(ff), len(app), r))
p = subprocess.run(["ffmpeg", "-v", "error", "-i", S.SOURCE, "-af", "asetrate=32400,aresample=48000", "-f", "f32le", "-"], capture_output=True)
ff = np.frombuffer(p.stdout, "<f4").astype(float)
w = 2400
g = []
for i in range(0, len(app) - w, w):
    a, b = app[i:i + w], ff[i:i + w]
    if np.sqrt(np.mean(b * b)) > 0.01:
        g.append((i / 48000.0, 20 * np.log10(np.sqrt(np.mean(a * a)) / np.sqrt(np.mean(b * b))),
                  np.corrcoef(a, b)[0, 1]))
g = np.array(g)
print("gain approved/ffmpeg per 50 ms window: median %.2f dB, p5 %.2f, p95 %.2f, min %.2f, max %.2f" % (
    np.median(g[:, 1]), np.percentile(g[:, 1], 5), np.percentile(g[:, 1], 95), g[:, 1].min(), g[:, 1].max()))
print("per-window corr: median %.5f, p5 %.5f, min %.5f" % (np.median(g[:, 2]), np.percentile(g[:, 2], 5), g[:, 2].min()))
for t, gg, c in g[::8]:
    print("  t %.2f gain %+.2f corr %.4f" % (t, gg, c))
# spectrum ratio by band
def bands(x):
    nf = 4096; win = np.hanning(nf)
    P = np.mean([np.abs(np.fft.rfft(x[i:i+nf]*win))**2 for i in range(0, len(x)-nf, nf//2)], axis=0)
    return P
f = np.fft.rfftfreq(4096, 1/48000)
Pa, Pf = bands(app), bands(ff)
for a, b in [(0,500),(500,1000),(1000,2000),(2000,4000),(4000,8000),(8000,12000),(12000,16000)]:
    m = (f>=a)&(f<b)
    print("band %5d-%5d: approved/ffmpeg %+.2f dB" % (a, b, 10*np.log10(Pa[m].sum()/Pf[m].sum())))
