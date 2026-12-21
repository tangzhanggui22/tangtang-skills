---
name: muse_prompt_harvest
description: 每周提示词库收割：从公开提示词仓/案例索引收结构化提示词，剥离卖账号与付费引流，署名入库供二创。
---

# 提示词收割（本地适配，糖糖 2026-12-21）

源（已审）：museaigen/awesome-muse-prompts（MIT，126 条结构化 JSON，fork 候选）；apimodels/muse-video-prompts（CC-BY-4.0，204 条带原作者链接，须署名）；cheercheung/awesome-muse-video-2-demos（CC BY 4.0 排除第三方，只读索引，不 fork，内含付费 API 引流不点）。

## 流程（每周一）
1. 拉源仓公开文件（只读），按题材分包：自拍 Vlog/时尚特写/舞蹈/复古/电影感/男友视角等。
2. 剥离：卖账号短链、付费生成站链接、赞助 API 一律删除，不进库不点击。
3. 每条入库字段：题材、提示词原文、出处链接、作者、许可证、适用线（Nana/美女/动画）、二创备注。
4. CC-BY 条目保留署名；原作者另有条款从其条款；无许可证仓（如 dichenxiang/muse-video-prompt）只学机制不复制原文。
5. 二创不照搬：拆镜头/动作/场景/叙事，换人物锚点与账号定位（见 muse_hot_dance_director、image_prompt_craft）。
6. 新条目同步链接表与大脑包；fork 待 GitHub 令牌扩权限后执行 awesome-muse-prompts 与 apimodels。
