"""Track the speaker's face x-position (0..1) every 0.5 s over the EDL ranges -> facetrack.json"""
import cv2, json, sys
src = sys.argv[1]; edl = json.loads(sys.argv[2])
cap = cv2.VideoCapture(src)
casc = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")
prof = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_profileface.xml")
out = []
for a, b in edl:
    t = a
    while t <= b + 1e-6:
        cap.set(cv2.CAP_PROP_POS_MSEC, t * 1000)
        ok, fr = cap.read()
        cx = None
        if ok:
            g = cv2.cvtColor(cv2.resize(fr, (960, 540)), cv2.COLOR_BGR2GRAY)
            fs = list(casc.detectMultiScale(g, 1.1, 5, minSize=(40, 40))) or list(prof.detectMultiScale(g, 1.1, 5, minSize=(40, 40)))
            if fs:
                x, y, w, h = max(fs, key=lambda f: f[2] * f[3])
                cx = (x + w / 2) / 960
        out.append([round(t, 2), None if cx is None else round(cx, 3)])
        t += 0.5
json.dump(out, open("facetrack.json", "w"))
print(len(out), "samples,", sum(1 for _, c in out if c is None), "misses")
