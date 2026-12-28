# First-5s Recut（首5秒重剪：Drop前置）

发明 #7（2026-12-26）。Nana Shorts 留存约5秒划走，EP43 公式要求最强 Drop 落在 0–2 秒。shorts_hook_meter 能量出死开头、publish_gate 能拦下——本技能负责修：自动找最强音频爆发点，把片子从 Drop 前 0.3 秒重剪，零视频额度、本地 ffmpeg、免费。

## 用法
```bash
python3 scripts/recut.py episode.mp4 -o episode-hook.mp4
python3 scripts/recut.py episode.mp4 -o out.mp4 --lead 0.5 --max-dur 30
```
原理：16kHz 单声道按 0.1 秒窗算 RMS，爆发分 = 相对前1秒的跳升 × 绝对响度，取全片最强点为 Drop。Drop 已在开头（起点<0.5秒）不重剪；无音轨/近无声直接拒绝。重剪后报首2秒能量前后对比，再用 shorts_hook_meter 复量钩子分。

## 实测（2026-12-26）
合成死开头样片（前5秒近无声、5.0秒爆发）：Drop 定位 5.0 秒准确，从 4.7 秒重剪，首2秒能量 -37.0dB→-6.3dB，钩子分 29→73。对已重剪成品再跑：正确判定「Drop已在开头，不用重剪」。
边界：只看音频爆发，画面钩子（造型亮相/硬切）不在内；真 Nana 片上 Drop 前的舞蹈段可能被剪掉，--lead 调大保留。样片 ~/workspace/goals/goal-3/hidden_files/daily-2026-12-26/（dead-opening.mp4→recut.mp4）。
