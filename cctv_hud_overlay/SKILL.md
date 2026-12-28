# CCTV HUD Overlay（监控固定机位后期合成）

2026-12-21 每日收录队首实践：@GeekCatX《抖音AI美女6赛道终极拆解》长文里「固定监控 CCTV 视角」赛道的机制落地。核心三条：①HUD/时间戳后期合成，绝不让 AI 模型画（必乱码）；②声音压低+闷掉，像真监控麦；③先定变现再选赛道——监控视角对应探店/日常反差，搬 YouTube 海外测流量，不碰国内抖音矩阵、不抄真人脸。

## 用法（本地 ffmpeg，免费，零视频额度）
```bash
python3 scripts/cctv_hud.py in.mp4 out.mp4 --cam "CAM 01" --place "SEOUL ST" \
    --start "2026-12-21 21:30:00" --ai-label
```
- 左上机位+地点、右上 REC+闪烁红点、左下真走时时钟、右下可选 AI-GENERATED 标；轻降饱和+噪点+暗角装监控画质；音频 lowpass 1800Hz + 音量 0.45（`--keep-audio` 可关）。
- 输入应是固定机位构图的原创素材（自有角色/授权素材）；上传 YouTube 仍要在后台勾 AI 声明，烧录标只是辅助。

## 实测（2026-12-21）
合成渐变底片（无真人、零额度）→ `~/workspace/your_files/daily-invent-2026-12-21/cctv-demo.mp4`，抽帧核对：CAM 01 SEOUL ST / REC 红点 / 时钟 21:30:02 正常走时 / AI-GENERATED 标齐。下一步：额度恢复后用自有角色固定机位素材出一条真样片测流量（养生操反差赛道同批排队）。
