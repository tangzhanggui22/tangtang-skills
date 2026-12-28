# Video Polish Line（视频收尾线：插帧+超分）

2026-12-26 做掉收录队首 @Yarad_ai「12仓AI视频工作室清单」适配：12仓逐仓审完（GitHub API 查许可证/活跃，2026-12-26），能落地的机制用本地 ffmpeg 原创实现，未抄上游代码。

## 12仓审仓结论
- 生成（FramePack/CogVideo/HunyuanVideo/LTX-Video/LTX-2）：多为 Apache-2.0（HunyuanVideo 自定义许可证 NOASSERTION 慎用），但全要独显大显存，VM 无 GPU——只学机制，等免费 GPU（Colab）再逐个试，不装本地。
- 特效：Video2X（AGPL-3.0，不抄码）/RIFE（MIT）超分插帧机制已适配成本技能 CPU 版；SAM2（Apache-2.0）分割跟踪、LatentSync（Apache-2.0）唇形同步都要 GPU，排队等免费 GPU，对 Nana/短剧对口优先 LatentSync。
- 剪辑：Shotcut（GPL-3.0 桌面软件，不需要）、Theatre.js（Apache-2.0，2024-08 后停更，与 hyperframes 重叠跳过）、auto-editor 已装、PySceneDetect 机制已装 scene_cut_analysis。
- 帖子建议「先选 FramePack+SAM2+Video2X」在无独显条件下不成立：先落地的是 Video2X/RIFE 的收尾机制。

## 用法
```bash
python3 scripts/polish.py in.mp4 -o out.mp4            # 2倍超分+帧率翻倍(上限60)+轻降噪锐化
python3 scripts/polish.py in.mp4 -o out.mp4 --scale 1.5 --fps 30
```
先插帧（源尺寸便宜）再超分；输出宽>2560 默认拒绝（CPU 太慢，--force 放行）；成品自动 ffprobe 校验尺寸/帧率。

## 实测（2026-12-26）
合成样片 320x240@15fps → 640x480@30fps 校验 OK；1920 宽默认2倍被闸门拒绝。注意：这是传统算法超分（lanczos+锐化），不是 AI 超分——糊片救不回细节，只适合低清素材上平台前的规整收尾；真 AI 超分等免费 GPU 上 Video2X/RIFE 原版。样片 ~/workspace/goals/goal-3/hidden_files/daily-2026-12-26/（low.mp4→polished.mp4）。
