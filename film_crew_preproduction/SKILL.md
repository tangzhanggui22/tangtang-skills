# Film Crew Pre-production

Role-based pre-production for **non-drama** video: brand films / TVC-style ads, product demos, logo idents, sci-fi and concept shorts, music-video concepts. Six professional lenses — director, writer, DP, art director, VFX, sound — review each stage in turn, and a 38-case benchmark library supplies technique by name instead of vague style adjectives. Output is a creative pack (script + storyboard + art direction + model-ready prompts). This skill plans; it does not generate media.

**Routing — use the sibling skill when it owns the job:**
- Dialogue-driven short drama / 漫剧 → `short_drama_preproduction` (locks, ledgers, speech-rate, prompt lint live there).
- Nana dance episodes and concerts → `ai_dance_video_production` (its lock table and beat rules govern).
- Reverse-engineering a finished reference video → `reference_video_teardown` (forensics first; this skill's case-matching is for planning, not teardown).
- A single multi-shot clip's prompt wording → `multishot_video_prompting` (this skill decides *what* the shots are; that one decides how to phrase them).

## Scene routing (pick one before any writing)

| Scene type | Triggers | Shape |
|---|---|---|
| `studio-ad` | 广告 / 棚拍 / TVC / 品牌片 | Product or brand is the hero; one idea, executed cleanly; end on the brand beat |
| `product-demo` | 产品 / 演示 / 功能介绍 / 开箱 | Feature → visible proof, in escalating order; hands and interaction carry it |
| `logo-animation` | LOGO / 片头 / 品牌演绎 | Seconds-long; one transformation idea; material and physics sell the mark |
| `sci-fi` | 科幻 / cyberpunk / 未来 | World rules first, then one human-scale story inside them |
| `custom` | none of the above | Default pipeline, no scene template |

Simple jobs (1–2 scenes, no characters, user in a hurry) take the fast track: content + visuals + script in one draft, one director pass, no multi-round review. Everything else takes the full pipeline.

## The pipeline (each stage ends with a director pass)

1. **Brief** (Director) — aspect ratio, platform/use, duration estimate, scene type, hard constraints. Unspecified locks are asked, never silently defaulted.
2. **Content** (Writer, Director reviews) — logline, structure, scene outline. No dialogue polish yet.
3. **Visual development** (Art Director, Director reviews) — palette with hex values, mood per scene, character/scene design. The `visual_cause` rule below is mandatory here.
4. **Script** (Writer → DP → Director) — lines, camera language, action, per-shot durations.
5. **Sound direction** (Sound Designer) — music style, SFX map, narration tone. Decided *before* the storyboard, not after: sound changes what the shots must show.
6. **Storyboard** — panels with stable shot IDs; every script scene covered or explicitly declared skipped.
7. **Pack + compile** (Director) — assemble the creative pack; then compile per target model (see Model compile). The storyboard/pack review is the **one final confirmation gate** with the user; earlier stages are internal unless a lock is missing.

**Loop discipline:** a stage gets at most 2 revision rounds; a rejection restarts that stage, not the whole project. A stage may not start until the previous stage's output exists and passed — no writing prompts for a script that hasn't passed, no storyboard before sound direction exists.

## The six lenses (what each one actually checks)

- **Director** — owns the one idea of the piece; kills anything that doesn't serve it; approves or sends back every stage.
- **Writer** — narrative technique: structure, suspense placement, what is shown vs withheld; in ads, the creative strategy (what the product *means*, not just what it does).
- **DP** — shot vocabulary (shot size / movement / lens), a lighting plan per scene (three-point baseline or a named subtractive scheme), composition grid, and a movement decision: every camera move must be motivated by an action or a reveal.
- **Art Director** — palette, materials, world/era consistency; enforces `visual_cause` (below).
- **VFX** — technique feasibility per shot: what is practical, what is generated, what will break (physics chains, transformations, crowd work) and the fallback for each.
- **Sound Designer** — music as structure (where it enters, drops, and stops), SFX as information, silence as a deliberate tool; narration tone locked before recording or generation.

## The visual_cause rule (anti-subjectivity)

No mood word stands alone. Every emotion/atmosphere label must be written with its visual cause — light direction, color temperature, intensity, atmosphere — in a form the DP and the downstream model can execute directly:

- ✗ "温暖的氛围" → ✓ visual_cause: "金色斜阳从左侧窗入，琥珀色主光，空气中可见浮尘"
- ✗ "压抑" → ✓ visual_cause: "低色温单光源自上而下，大面积暗区，人物面部一半沉入阴影"

Palette discipline: all scenes' key hues stay within ~30° of each other on the color wheel unless a scene is a deliberate, declared contrast. Every palette entry carries hex values, not color names alone.

## Case library — steal technique by name

Naming a benchmark case is faster and more precise than describing a style ("按 HONDA-COG 的连锁反应叙事" beats three paragraphs of adjectives). Pick 1–2 cases per project, and steal **per dimension** — a case's narrative technique, camera language, color/art, VFX approach, sound design, and (for commercials) creative strategy are separable; take the dimensions that fit, leave the rest. The full per-dimension breakdowns live in the source repo (credited below); this index is the lookup table.

| ID | Case | Type | Scene | Core techniques |
|---|---|---|---|---|
| HONDA-COG | 本田 The Cog / 齿轮 (2003) | commercial | product-demo | 鲁布·戈德堡连锁反应， 产品零件即角色， 实拍无CG, 精密工程 |
| APPLE-1984 | Apple 1984 (1984) | commercial | sci-fi | 反乌托邦， 品牌宣言， 电影级广告， 敌我冲突 |
| GUINNESS-SURFER | Guinness Surfer / 冲浪者 (1999) | commercial | studio-ad | 等待的史诗， 黑白， 品牌隐喻， 无产品广告， 文学化旁白 |
| IKEA-LAMP | IKEA Lamp / 台灯 (2003) | commercial | product-demo | 物的人类化， 情感反转， 黑色幽默， 打破第四面墙 |
| CHANEL-NO5-FILM | Chanel No.5 The Film (2004) | commercial | studio-ad | 奢侈品广告， 明星叙事， 产品即逃离现实的隐喻， 电影级TVC |
| SONY-BALLS | Sony Bravia Balls / 彩球 (2005) | commercial | product-demo | 色彩爆炸， 超大规模实拍， 纯视觉奇观， 音乐驱动， 无CG |
| COCA-COLA-HAPPINESS-FACTORY | 可口可乐 快乐工厂 (2006) | commercial | studio-ad | 全CGI微观世界， 产品=魔法源泉， 无对白纯视觉 |
| OLDSPICE-MAN | Old Spice The Man Your Man Could Smell Like (2010) | commercial | studio-ad | 单镜头喜剧， 连续转场， 荒诞推销， 打破第四面墙 |
| VOLVO-SPLIT | Volvo The Epic Split / 史诗级劈叉 (2013) | commercial | product-demo | 产品演示即表演， 极简叙事， 一镜到底， 人体极限 |
| JOHNLEWIS-PENGUIN | John Lewis Monty the Penguin (2014) | commercial | studio-ad | 圣诞叙事， 情感延迟释放， 儿童视角， CGI角色 |
| NIKE-YCS | Nike You Can't Stop Us (2020) | commercial | product-demo | 分屏匹配剪辑， 档案素材， 隐喻剪辑， 品牌精神 |
| APPLE-WH | Apple Welcome Home / HomePod (2018) | commercial | studio-ad | 物理空间扭曲， 单镜头错觉， 色彩情绪分区， 舞蹈编排 |
| APPLE-DB | Apple Don't Blink / 别眨眼 (2019) | commercial | product-demo | 高速剪辑， 产品密度， 节奏递增， 极简旁白， 信息压缩 |
| APPLE-FLASH | Apple 快闪产品美学 (AirPods Pro 3 / MacBook Neo, 2025) | commercial | product-demo | 快闪美学， 超短片， 音乐驱动， 无旁白， 手部编舞 |
| IPHONE-AIR | iPhone Air 产品片 (2025) | commercial | product-demo | 极致轻薄， 悬浮/失重美学， 工业解剖 |
| IPHONE17PRO | iPhone 17 Pro 产品片 (2025) | commercial | product-demo | 制造过程叙事， 材质配色， 工业设计解说 |
| IPAD-AIR-M4 | iPad Air M4 产品片 (2026) | commercial | product-demo | 场景融入， 生活即创作， 单一色彩视觉锚点 |
| MACBOOK-NEO | MacBook Neo 产品片 (2025) | commercial | product-demo | 解构重组， 手部交互， 零件装配叙事 |
| APPLE-EVENT-HIGHLIGHTS | Apple 发布会集锦 Catch up quick (2025) | commercial | product-demo | 密度叙事， 7产品2分半， 信息压缩， 女声旁白 |
| APPLE-EDUCATION | Apple 教育品牌片 (2025) | commercial | custom | 使命叙事， 产品即工具， CGI隐喻， 师生共创 |
| LJZ-COFFEE | 陆家嘴咖啡节十周年宣传片 (2025) | commercial | studio-ad | 微缩模型， 移轴摄影， 地标艺术， 庆典叙事 |
| LOUVRE-MAP | 卢浮宫×浦东美术馆 图案的奇迹 (2024) | commercial | studio-ad | 猫视角叙事， 双城蒙太奇， 反射转场， 图案美学 |
| BJIFF-SWIFT | 北京国际电影节宣传片 (2024) | commercial | custom | 雨燕POV, 电影嵌套， 地标， 影史致敬 |
| PUDONG-CAT | 文明浦东·橘猫篇 (2024, AI生成） | commercial | custom | 橘猫POV, 韦斯安德森式， 去政务化叙事 |
| VOLCENGINE-FL | 火山引擎 Force Link 武汉站宣传片 (2024) | commercial | sci-fi | POV过山车， 赛博国潮， 地标， AI隐喻 |
| BR2049 | 银翼杀手2049 (2017) | film | sci-fi | 赛博朋克， 巨物美学， 色彩叙事， 减法灯光 |
| WANDERING-E | 流浪地球 (2019) | film | sci-fi | 巨物工程， 冰冻末日， 集体主义科幻 |
| PACIFIC-RIM | 环太平洋 (2013) | film | sci-fi | 巨型机甲， 机械重量感， 雨夜战斗 |
| WKW-ML | 花样年华 (2000) | film | custom | 框架构图， 慢快门步印， 色彩饱和， 旗袍叙事 |
| KOYAANISQATSI | 失衡生活 (1982) | documentary | custom | 延时/慢动作， 无对白， 极简音乐结构， 工业vs自然 |
| PIPER | Pixar 鹬 (2016) | animation | custom | 无对白叙事， 非人类主角， 成长弧线 |
| COSMOS-L | Cosmos Laundromat (2015) | short-film | sci-fi | 材质渲染， 自然光， 非人类主角， 环境叙事 |
| ACHROMA | ACHROMA / 失色 (2024, AI短片） | short-film | sci-fi | 色彩隐喻， 风格迁移， AI生成短片 |
| OKGO-TOM | OK Go The One Moment (2016) | music-video | product-demo | 超高速摄影， 精密计时， 单镜头实拍， 破坏即创作 |
| MACHINE-HALLUCINATION | Refik Anadol 机器幻觉 (2019) | experimental | custom | AI数据雕塑， 粒子数据场， 非叙事纯视觉， 沉浸式 |
| PIXAR-LOGO | Pixar Luxo Jr. 片头 | logo-animation | logo-animation | LOGO角色化， 物理喜剧， 无对白微叙事， 品牌IP化 |
| APPLE-EVENT-LOGO | Apple Event 开场LOGO动画合集 (2019–2024) | logo-animation | logo-animation | 单场次定制， 粒子系统， 液态金属， 手绘线条 |
| NIO-10TH-LOGO | 蔚来十周年标识焕新 (2024) | logo-animation | logo-animation | 材质变换， 品牌里程碑， 设计驱动 |

## Model compile (last step before generation)

A creative pack is not yet model input. Before any generation:
1. **Choose the target model first** — its grammar, segment-duration cap, and reference slots decide the compile format; never compile model-agnostically and patch later.
2. **Compile each shot** into the model's prompt structure with: narrative anchor (what this shot must land), subject/action, camera in the model's own movement vocabulary (translate — the same move has different names per model), lighting/palette from `visual_cause`, and explicit reference mapping (which reference image controls identity / first frame / style — one job per reference).
3. **Estimate cost** (segments × retries) before generating, and show it when the budget is a shared daily cap.

## Not adopted from the source

- The Python toolchain (`validate_state.py`, `prompt_assembler.py`, HTML/XLSX exporters, index builder) — read and verified as genuine utilities, but **not run and not copied**; this workspace's gate discipline is enforced in-document (as in `short_drama_preproduction`), and deliverables here are markdown packs, not HTML/Excel exports.
- The 42 KB JSON project-state schema and phase-gate YAML machinery — heavier than this workspace needs; the loop and gate rules above carry the same discipline at a fraction of the weight.
- The per-case full texts (10–67 KB each) — the index above is the working layer; fetch a case's full breakdown from the source repo when a project actually picks that case.

## Sources and credit

- Six-role crew structure, 8-stage gated pipeline, scene routing, `visual_cause` anti-subjectivity rule, model-compile step, and the 38-case library (index data above): adapted from `muse-video-skill` by Jiang Yong Luo (github.com/LuoJiangYong/muse-video-skill, **MIT License**, © 2026 Jiang Yong Luo; verified first-hand 2026-12-05: 294 stars, 60 forks, v0.36.7, last push 2026-09-30).
- Condensation and re-routing are this workspace's: the source's JSON-state/script machinery was dropped (see Not adopted), and drama/dance/teardown work is routed to the sibling skills named at the top.
