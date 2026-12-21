---
name: motion_design_principles
description: 动效判断层：timing/easing/编排/层级，给 HyperFrames 与 cinetic 运镜做动效决策。
---

# 动效原则（本地适配，糖糖 2026-12-21）

机制参考 LottieFiles/motion-design-skill（MIT，纯 Markdown 无脚本，fork 候选）。

## 要点
- Timing：入场快出场更快；强调动作给停顿呼吸，别匀速到底。
- Easing：自然减速（ease-out）为主，弹性只给俏皮点缀；线性=廉价感。
- 编排：主元素先动、次元素错峰 60–120ms 跟进；同屏动效不超过三个焦点。
- 层级：动效服务信息层级，标题>数据>装饰；背景动效降速降幅不抢戏。
- 卡点：动效峰值对齐音乐重拍（配合 scene_cut_analysis 的节拍检测），打击帧对齐见 Stick Dojo 卡点规矩。
- 验收：逐帧看 overshoot/穿模/文字可读；动效关掉后画面仍成立才算合格。
