#!/usr/bin/env python3
"""ffmpeg 场景切点检测。用法 scene_cuts.py video.mp4 [threshold]"""
import subprocess, sys, re
v = sys.argv[1]; th = sys.argv[2] if len(sys.argv) > 2 else "0.4"
r = subprocess.run(["ffmpeg", "-i", v, "-filter:v", f"select='gt(scene,{th})',showinfo",
                    "-f", "null", "-"], capture_output=True, text=True)
cuts = [float(x) for x in re.findall(r"pts_time:([0-9.]+)", r.stderr)]
print("cuts:", cuts)
print("shots:", len(cuts) + 1)
