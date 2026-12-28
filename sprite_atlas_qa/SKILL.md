---
name: sprite_atlas_qa
description: Animated mascot/pet/game sprite atlas production QA — canonical identity lock, per-state rows, deterministic atlas validation, contact-sheet review. Adapted from OpenAI hatch-pet + game-studio sprite pipeline for 糖糖/团团/Nana mascots and game sprites.
---

# Sprite Atlas QA（本地适配，糖糖 2026-12-21）

来源审计：openai/skills 已弃用（README 明示改用 openai/plugins）；hatch-pet 在 skills/.curated/hatch-pet（Apache-2.0），skill-creator 在 skills/.system（Apache-2.0）；game-studio 不在 openai/skills，在 openai/plugins 的 plugins/game-studio（plugin.json 标 MIT，含 9 个子技能：game-studio/game-playtest/game-ui-frontend/phaser-2d-game/react-three-fiber-game/sprite-pipeline/three-webgl-game/web-3d-asset-pipeline/web-game-foundations）。上游代码未执行（克隆触发执行风险检查，只读文本）；本技能原创重写，未复制上游文件。

## 危险默认（已禁用/不适用）
- hatch-pet 强绑 Codex：$imagegen 委托、CODEX_HOME 打包、8x9/192x208 宠物契约、删 generated_images 原图。本地只借机制，生成走 Muse 媒体工具，规格按项目定，不删任何原图。
- game-studio 与现有 game_dev_studio 大面积重复（Phaser 默认、Three/R3F 路由、playtest）——不单独装；只吸收 sprite-pipeline 的「生成与归一化分离」并入本技能。playtest 已在 game_dev_studio 验收环覆盖。
- 品牌吉祥物发现流程：只学「不抄 logo/可读标记/标语」一条，本地角色全原创，不做 prospect 品牌宠物。

## 机制（本地版）
1. **身份锁**：先定一张 canonical 基准图（脸/比例/材质/配色/道具/剪影），所有状态行都以它为参照生成；只有基准图可纯文生，其余行必须带参照。
2. **状态行分离**：每个状态（idle/移动/挥手/跳/失败/等待/工作/审视等）独立一行、独立语义，不从别的行派生（唯一例外：左右移动可镜像，但须逐帧镜像保时序、且身份/道具侧别经目视确认可翻）。
3. **透明不变量**：精灵格外全透明，未用格全透明，透明像素不得残留隐藏 RGB；特效必须贴着剪影、不透明、硬边、非色键色；禁分离星星/速度线/投影/光晕/文字/网格线——这些都会破坏抠图与组件提取。
4. **确定性组装**：生成只产行条，几何（格尺寸/行列/帧数）由脚本组装校验，不靠生成图自觉对齐；行内尺度/基线漂移先查提取方式（稳定槽位）再决定重生。
5. **双重 QA**：脚本校验（尺寸/空格/残留）必要不充分；必须看联系表+逐行动画预览，身份漂移/步态不交替/方向反了/idle 实际静止=打回，只重生最小失败行。
6. **小尺寸可读**：剪影在目标格尺寸内一眼可辨，细节大到在该尺寸可读；先 idle+一个移动行验证身份与步态，再批量其余行。

## 本地脚本
`scripts/atlas_check.py`（原创，需 Pillow）：校验图集尺寸可被格整除、指定行帧数内格非空、帧外格全透明、透明像素无 RGB 残留。用法见 --help。只读。
