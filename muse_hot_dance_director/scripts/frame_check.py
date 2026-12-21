#!/usr/bin/env python3
"""抽帧验收：按时间点抽帧拼成一张图。用法 frame_check.py video.mp4 out.jpg [t1 t2 ...]"""
import subprocess, sys, os, tempfile
v, out = sys.argv[1], sys.argv[2]
times = [float(x) for x in sys.argv[3:]] or [0, 2, 5.0, 7.6, 9.5]
with tempfile.TemporaryDirectory() as d:
    frames = []
    for i, t in enumerate(times):
        f = os.path.join(d, f"f{i}.jpg")
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", str(t), "-i", v,
                        "-frames:v", "1", "-vf", "scale=270:-1", f], check=True)
        frames.append(f)
    inputs = sum([["-i", f] for f in frames], [])
    fc = "".join(f"[{i}:v]" for i in range(len(frames))) + f"hstack=inputs={len(frames)}"
    subprocess.run(["ffmpeg", "-y", "-v", "error", *inputs, "-filter_complex", fc, out], check=True)
print(out, "times=", times)
