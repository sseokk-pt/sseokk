#!/bin/bash
# Cut the EDL ranges of the source into one base-timeline video (for layouts that place the landscape clip).
# usage: ./make_base.sh assets/video/source.mp4 '[[3.0,7.0],[26.0,74.0]]' assets/video/base.mp4
set -e
python3 - "$1" "$2" "$3" <<'PY'
import json, subprocess, sys
src, edl, out = sys.argv[1], json.loads(sys.argv[2]), sys.argv[3]
v = "".join(f"[0:v]trim={a}:{b},setpts=PTS-STARTPTS[v{i}];[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS[a{i}];" for i, (a, b) in enumerate(edl))
c = "".join(f"[v{i}][a{i}]" for i in range(len(edl))) + f"concat=n={len(edl)}:v=1:a=1[v][a]"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-filter_complex", v + c, "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-r", "30", "-c:a", "aac", "-b:a", "160k", out], check=True)
PY
