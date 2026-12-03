"""Make a face-following vertical crop (1080x1400) of the EDL ranges -> assets/video/reframed.mp4
usage: reframe.py SRC EDL_JSON [default_cx]"""
import cv2, json, subprocess, sys
import numpy as np
src, edl = sys.argv[1], json.loads(sys.argv[2])
default = float(sys.argv[3]) if len(sys.argv) > 3 else 0.42
FIXED = {int(k): v for k, v in json.loads(sys.argv[4]).items()} if len(sys.argv) > 4 else {}  # range index -> fixed cx
import os
OW, OH, FPS = 1080, int(os.environ.get("REFRAME_H", 1400)), 30
OUT = os.environ.get("REFRAME_OUT", "assets/video/reframed.mp4")
cap = cv2.VideoCapture(src)
casc = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")

# 1) sample face x every 0.25 s, keeping the box nearest the running estimate
samples = []
for a, b in edl:
    est = default
    for t in np.arange(a, b + 1e-6, 0.25):
        cap.set(cv2.CAP_PROP_POS_MSEC, t * 1000); ok, fr = cap.read()
        cx = None
        if ok:
            g = cv2.cvtColor(cv2.resize(fr, (960, 540)), cv2.COLOR_BGR2GRAY)
            boxes = casc.detectMultiScale(g, 1.1, 6, minSize=(60, 60))
            cands = [(x + w / 2) / 960 for x, y, w, h in boxes]
            if cands:
                c = min(cands, key=lambda v: abs(v - est))
                if abs(c - est) < 0.18:
                    cx = c; est = 0.7 * est + 0.3 * c
        samples.append((a, b, t, cx))
# 2) per range: fill gaps, median filter, then heavy smoothing
track = {}
for ri, (a, b) in enumerate(edl):
    if ri in FIXED:
        ts = np.array([a, b]); track[(a, b)] = (ts, np.array([FIXED[ri], FIXED[ri]])); continue
    pts = [(t, c) for (aa, bb, t, c) in samples if aa == a]
    ts = np.array([p[0] for p in pts]); cs = np.array([np.nan if p[1] is None else p[1] for p in pts])
    if np.all(np.isnan(cs)):
        cs[:] = default
    good = ~np.isnan(cs); cs = np.interp(ts, ts[good], cs[good])
    med = np.array([np.median(cs[max(0, i - 3):i + 4]) for i in range(len(cs))])
    sm = med.copy()
    for i in range(1, len(sm)):
        sm[i] = sm[i - 1] + 0.25 * (med[i] - sm[i - 1])
    track[(a, b)] = (ts, sm)
# 3) render frames
scale = OH / 1080; SW = int(round(1920 * scale))
ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{OW}x{OH}", "-r", str(FPS), "-i", "-",
                       "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-pix_fmt", "yuv420p", "assets/video/_reframe_v.mp4"], stdin=subprocess.PIPE)
for a, b in edl:
    ts, sm = track[(a, b)]
    cap.set(cv2.CAP_PROP_POS_MSEC, a * 1000)
    n = int(round((b - a) * FPS))
    for k in range(n):
        ok, fr = cap.read()
        if not ok: break
        t = a + k / FPS
        cx = float(np.interp(t, ts, sm))
        big = cv2.resize(fr, (SW, OH), interpolation=cv2.INTER_LANCZOS4)
        x0 = int(min(max(cx * SW - OW / 2, 0), SW - OW))
        ff.stdin.write(big[:, x0:x0 + OW].tobytes())
ff.stdin.close(); ff.wait()
# 4) audio: same ranges, concatenated
parts = "".join(f"[1:a]atrim={a}:{b},asetpts=PTS-STARTPTS[a{i}];" for i, (a, b) in enumerate(edl))
cat = "".join(f"[a{i}]" for i in range(len(edl))) + f"concat=n={len(edl)}:v=0:a=1[aout]"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "assets/video/_reframe_v.mp4", "-i", src, "-filter_complex", parts + cat,
                "-map", "0:v", "-map", "[aout]", "-c:v", "copy", "-c:a", "aac", "-b:a", "160k", "-shortest", "-movflags", "+faststart",
                OUT], check=True)
json.dump({f"{a}-{b}": [[round(float(t), 2), round(float(c), 3)] for t, c in zip(*track[(a, b)])] for a, b in edl}, open(OUT.replace(".mp4", "").replace("assets/video/", "facetrack-") + ".json" if "REFRAME_OUT" in os.environ else "facetrack.json", "w"))
print("ok")
