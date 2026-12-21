---
name: scene_cut_analysis
description: 参考视频拆解量化：镜头切分、剪辑节奏、节拍/鼓点检测，CPU 可跑。拆爆款与卡点用。
---

# 拆镜与节拍分析（本地适配，糖糖 2026-12-21）

依赖候选（fork 待令牌扩权限）：Breakthrough/PySceneDetect（BSD-3，镜头切分）、librosa（ISC，节拍检测）；未装前用 ffmpeg 场景检测兜底 scripts/scene_cuts.py。

## 用法
- 拆参考视频：切点列表+每镜时长+节奏曲线，喂 reference_video_teardown 做钩子/完播分析。
- 卡点：节拍点对齐动作峰值（Nana Drop、Stick Dojo 打击帧）；librosa 装后用 beat_track，未装用 ffmpeg astats 近似并标注精度。
- 只拆有权参考的公开视频学规律，不搬运原片商用。
