---
name: cinetic_motion_directing
description: Motion-design directing for launch/feature/explainer code films — timed word rehearsal, join-carry test, pace review, muted-phone QC. Use with hyperframes/explainer_video/video_code_studio as the directing layer, not a renderer.
---

# Cinetic Motion Directing（本地适配，糖糖 2026-12-21）

来源审计：Leonxlnx/cinetic（MIT ©2026 Leonxlnx）。上游代码未执行（克隆触发执行风险检查，只读文本）。本技能为原创重写的机制提炼，未复制上游文件/脚本。

## 审计结论 / 危险默认（已禁用）
- 上游含两套：cinetic-studio（Python+FFmpeg，可选 numpy/scipy/skia/uharfbuzz/opencv）与 cinetic（Remotion kit，Node22+/Chromium）。**不装 Remotion kit**：与 hyperframes 重复，且 Remotion 商业授权不如 Apache-2.0 的 HyperFrames 适合变现频道（见 hyperframes 技能）。
- 上游安装方式含 `npx skills add` 自动安装——按站规禁用，永不运行。
- 上游声音目录链接第三方录音，各自条款；取音/取 logo 需联网。本地规则：只用自有/已核许可素材，逐条记 credits，未核许可不进成片。
- 与现有分工：explainer_video=讲解片生产，hyperframes=渲染引擎，video_code_studio=选型/逆向；本技能只补**导演与节奏 QC** 这一层，不重复渲染。

## 导演流程（机制）
1. **一句话先行**：用观众语言写一句「产品+有用变化」，在画面能补完处断句；删掉只报幕/重复可见标签的行。先只播文字（无画面）排练，观众能否向朋友复述？
2. **前 2 秒**：给一个只有本产品能可信展示的可见变化；无参考时先草拟 3 个差异大的开头（结果先行/动作中断/细节变全景），选最具体、静音可懂的。
3. **一个视觉规则**：选一条规则多方式展开（如选中色扫过画面→网格竞速→落在可调处），中点前后各至少一个难忘动作；最难的衔接先在全速下测。
4. **一处阅读**：同一时刻一个阅读点，短语 1–5 词优先，基线在阅读期稳定，周围运动幅度远大于文字；无衬线、常规/中字重，不堆大标题。
5. **衔接携带测试（join test）**：每个转场写清「什么被带过去」（词/物/色/位置）；什么都不带=只能在节拍上硬切。逐帧看衔接，不看联系表下结论。
6. **节奏**：每句可读行内 2–3 次视觉发展；3 秒只有光标/慢推/装饰循环=再切一刀或缩短。粗剪先查最弱段 vs 最强段（同速播放），弱段要么有意呼吸、要么收紧。
7. **声音**：先选曲再锁画面；两个候选同响度对同一画面切换听；动作接触点单独对齐实际起音（trim 后），留白也是一种设计。成片约 -15~-14 LUFS、真峰 <-1 dBTP（网络交付参考）。
8. **终检看导出文件**：静音+手机宽度看一遍（开头承诺/中点证据/结尾记忆点），再带声看；查时长、帧数、色彩标签、音轨存在；结尾干净静止约 1–1.5s，无漂移/晚闪。
9. **时长挣得**：单功能约 16–22s、更新 20–28s、发布 22–32s、视觉文章 25–38s 为起点，按内容与音乐切，不拉长同一演示。

## 本地脚本
`scripts/beat_sheet_check.py`（原创，纯标准库）：校验 beat JSON 的开头时限、阅读时长（≥词数/3s 且≥0.8s 参考）、空档、衔接携带字段。用法见脚本 --help。只读输入，不联网、不写文件（除 stdout）。
