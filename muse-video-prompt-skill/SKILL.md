---
name: "muse-video-prompt-skill"
description: "Prompt engineering workflow skill for Muse built-in video generation (Muse Video): six-part prompt templates → generation → multi-segment stitching → frame verification. Muse 内置视频提示词实战：写提示词 → 生成 → 拼长片 → 抽帧验证的完整闭环。"
---

# Muse Video Studio — 内置视频实战工作流

> 出处：适配自 github.com/masonmosen/muse-video-prompt-skill（MIT，见 LICENSE，Copyright (c) 2026 Mason Mosen）。
> 本地改动：删除原作者个人对白口音默认；不存在的外部技能引用换成本工作区现有技能；验证步换成本工作区质量门（见下）。保留"不承诺锁脸"边界。

## Purpose
Muse 内置视频（Muse Video）从提示词到成片的完整闭环：写提示词、生成、长片分段拼接、抽帧验证。不做锁脸承诺；需要锁脸的线走 Seedance 第三方。

## Workflow
1. **镜头设计**（可选上游）：复杂镜头先用 `muse_video_crew / multishot_video_prompting（本工作区现有技能）` 做导演风格匹配与镜头决策，其输出的可执行 prompt 直接作为本流程的提示词素材。简单需求跳过。
2. **写提示词**：按 `references/prompt-template.md` 六段式模板写；muse_video_crew / multishot_video_prompting（本工作区现有技能） 的输出按模板字段归位。用户定稿后原样传入 `media.generate_video`，不擅自改写、扩写。对白语言无默认口音、按项目定，见 `references/dialogue.md`，单独标注后附加。
3. **生成**：纯文本优先；要用参考图时，先确认文件存在且文件名为 ASCII（中文文件名上传会被上游 400 拒绝）。能力边界见 `references/model-notes.md`。
4. **长片（>10 秒）**：按节拍拆成多段，每段一个独立提示词；后一段用前一段的 `resume_from_snapshot_id` 接续，保证人物场景连贯；最后 ffmpeg 拼接。见 `references/stitch-workflow.md`。
5. **验证**：每段用 `bin/extract_frames.py` 抽帧自查（脚本只调本地 ffprobe/ffmpeg，不联网、不读凭据；不想跑脚本时照模板手工抽帧即可）；正式审片走本工作区质量门（见下）+ `defect_audit`。
6. **沉淀**：每个实验写一张案例卡进 `references/cases/`（提示词要点、结果、偏差、教训）。

## 相关 Skills
- 上游（生成前）：`muse_video_crew / multishot_video_prompting（本工作区现有技能）` —— 电影镜头设计与导演风格匹配，输出可执行 prompt。
- 下游（生成后）：`defect_audit + 糖糖整集审片（本工作区现有流程）` —— AI 导演审片：技术完整性、连续性、生成痕迹检查，输出发布结论与返修方案。
- 链路见 `references/integration.md`。

## 质量门（本工作区，2026-12-10 起，优先于原仓库验证步）
上传/交付前糖糖必须整集看完，逐项过：
1. 真动镜头（禁止静态慢推充数）；0–3 秒有钩子、每 ~15 秒一个节拍、一个清楚的故事。
2. 锁脸与签名细节每镜一致（角色剪影可辨、标志服装/道具不丢）；但仍**不承诺锁脸**——这是模型边界，漂移就重抽/返修，不拿话术包装。
3. 招牌/画面文字无乱码；有乱码即不合格。
4. 声音像人、对白自然（有对白时）；音频/口型整集播放验，没验过不说没问题。
5. 低于门槛：拒收重拍该段，不上传。EP01 为基准。

## Output Contract
- 成片视频文件（`workspace/prompt-experiments/<日期>/`）；长片额外交付拼接版，保留分段文件。
- 抽帧自查结论：哪些吃进了提示词、哪些偏了、偏差原因推测。
- 明确列出需用户终验的项（音频、口型、动态细节），不含糊。

## Operating Rules
1. 所有回复用简体中文。
2. 提示词以用户定稿为准；我写的版本先给用户看，确认后再跑。
3. 不承诺人物锁脸、不保证参考图一定像——这是模型能力边界（见 `references/consistency.md`），动手前先说。
4. 单条 10 秒是硬上限；用户要更长，主动给分段拼接方案，不只丢一条 10 秒。
5. 参考图只传 ASCII 文件名；`/tmp` 是临时的，传图前先确认文件存在。
6. 每次生成后必须抽帧看过再交付；没看过的片子不说"没问题"。
7. 任何情况下不编造画面/声音细节——没验过的就说没验过。
