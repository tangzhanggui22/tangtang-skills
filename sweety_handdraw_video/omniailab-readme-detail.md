# OmniAiLab AI导演 — README 细则（detail）

配套主文档：`dependencies/omniailab-ai-director/README_EN.md`（v2.3.0）。本文件收纳原 README_EN 的安装、快速开始、模型口径、29 条坑表、FAQ、系统要求与贡献/许可细则；主文档只保留速览与硬规则。

## 安装（整包复制，勿只拷 GUIDE.md）

| 工具 | 放置位置 | 调用方式 |
|---|---|---|
| Codex（推荐） | 项目内 `<project>/skills/omniailab-ai-director/`，并在项目根 `AGENTS.md` 加一行：`For film production tasks: first read skills/omniailab-ai-director/GUIDE.md and follow its workflow.` | 说 "start making the film per GUIDE.md" |
| Claude / Claude Code | 个人：`~/.claude/skills/omniailab-ai-director/`；项目：`<project>/.claude/skills/omniailab-ai-director/` | 输入 `/omniailab-ai-director`，或直接描述任务 |
| WorkBuddy | 用户级：`~/.workbuddy/skills/omniailab-ai-director/`；项目级：`<project>/.workbuddy/skills/omniailab-ai-director/` | 新会话出现在技能列表，说 `$omniailab-ai-director 开始` |
| OmniAiLab | 官网 https://www.omniailabx.com/plugin 下载（Windows 本地版 v0.8.16），或百度网盘镜像（提取码 `2gff`）；整包放入客户端所示技能目录 | 新会话出现在技能列表，说 `$omniailab-ai-director 开始` |

推荐克隆安装（仓库公开，随时是最新版）：

```bash
git clone https://github.com/tomatoparkdao/omniailab-ai-director.git \
  ~/.workbuddy/skills/omniailab-ai-director
```

更新：`git pull`。整包必含 `GUIDE.md`、`VERSION`、`openai.yaml`、`references/`、`examples/`；少一个目录运行链就断。

## 快速开始

剧本三种来源：
1. 上传锁定剧本 → 直接进 P0。
2. 什么都不给只说 "start" → 先问"有剧本还是一句话创意"，绝不自动加载内置剧本；只有说 "run the default project" / "do Floor 17" 才跑内置样例《17楼》（30 秒悬疑短片）。
3. 给一句话创意/片名 → 先写一版锁定剧本供确认，再进 P0；剧本长度 30 秒–5 分钟。

启动命令：`$omniailab-ai-director start`。

开工前定两件事：故事必须锁定（中途改戏、加角色/场景会作废已生成资产）；交付规格先定（默认 1080p/16:9/24fps/MP4；竖屏/方形在 P1 说，P1 后改规格要返工）。

你只有两种回复：
- 放行下一阶段（仅这四词开闸）：`confirm / pass / locked / continue`
- 按位置提修改（留在本阶段原地重做）：如 `change the lighting in item 3 to side-backlight`、`change shot 07 from a wide to a medium close-up`

只要单个能力（说 "only do …" 即可跳过全流程）：

| 想要什么 | 直接这样说 | 得到 |
|---|---|---|
| 图像提示词 | `image only — give me the prompt for this shot` | 可直接投喂的图像提示词（画风档、构图、光位） |
| 视频提示词 | `video prompt only — how do I shoot this shot` | 16 块固定顺序的完整视频提示词，过十一铁律 |
| 表演设计 | `performance only — how should this character play this scene` | 表演任务块：目标/障碍/策略，逐节拍 |
| 情绪控制 | `emotion only — how do I play this crying scene` | 全片情绪曲线或单镜情绪引擎输出 |
| 画风选型 | `give me the look menu` / `use D01 + C04 + R01 + S2` | 视觉语言档位与现成措辞 |
| 美学推荐 | `which film aesthetic fits this scene` | 2–3 个电影级配方候选，各一句理由 |
| 打斗编排 | `how should this fight go — give me a high-energy fight prompt` | 帧链、带矢量的命名动作、money-shot 时间线 |
| 站位调度 | `how should these people stand` / `the positions shifted again in the next shot` | 站位基线＋跨镜锁定（多人同框必用） |
| 机位布光 | `what lens and light for this shot` / `how do I light the whole film` | 按类型/场景/人物/剧情节点查表得出的机位布光方案 |
| 导演风格 | `who should direct this` / `can I mix Wong Kar-wai with Fincher` | 2–3 导演候选与理由，或混搭方案与禁用清单 |

越具体越省返工：①完整锁定剧本 ②交付规格（画幅/分辨率/帧率/时长）③硬约束（不许出现什么、必须出现什么）。

## 模型口径（全片唯一事实源，勿混入其他平台模型名）

| 用途 | 模型 | 何时用 |
|---|---|---|
| 角色生成/一致性 | Seedream 5.0 | P2 角色板首选，跨镜最稳 |
| 场景/环境母板 | Flux | P3 地点板、环境色卡、空镜 |
| 道具/产品母板 | Nano Banana Pro（香蕉Pro） | 须精确复现物理细节与材质 |
| 图像编辑（首选） | Nano Banana Pro（香蕉Pro） | 局部修改、状态变更、细节修复最强 |
| AI 质感粗修 | Seedream | 生成发塑料/糊时 |
| 局部微编辑/视角变更 | Qwen Image | 只改一小块或换地点视角不改风格 |
| 图像：通用生成（常用） | image2 | 日常资产，快且便宜 |
| 图像：中文文字/封面/海报/故事板 | **image2.5** | 画面出现中文即首选；中文字形与版式最强（强于香蕉Pro），角色一致性与故事板连续性最佳 |
| 视频：人物 | Seedance 2.5 | 有表演与对白的镜头 |
| 视频：特效/变形 | Kling O3 | 变身、爆炸、morphing |
| 视频：道具特写 | Vidu | 小物件插入与产品展示 |
| 视频：备选/试水 | Wan 2.6 / Seedance 2.0 Fast | 先试便宜版，再定最终模型 |

硬约束：画面出现中文文字（招牌、包装、海报、封面、书籍、屏幕/字幕板、路牌）或交付物本身是封面/海报/故事板整板时，一律优先 image2.5，不得把香蕉Pro 当默认。

## 29 条坑表（按"发生概率×严重度"排序；P1/P4/P5 确认前扫一遍）

1. 多人站位跨镜漂移（上镜在左下镜没了）→ 每场景一份站位基线，逐镜取数只改变化字段，无坐标变化证据不许改站位。
2. 写视频提示词跳过表演与情绪 → 必须先 ACTING 出本镜表演段落＋EMOTION 出情绪层，再交 CINEDANCE 合成。
3. 画面有中文却用默认图像模型 → 中文文字/封面/海报/故事板一律优先 image2.5。
4. 把 16:9、10 秒、模型名写进提示词正文 → 画幅/分辨率/时长/模型名归平台 UI，绝不进正文。
5. 堆"不要 XX""排除 XX" → 一律正向表达（"排除数字感"→"photochemical film texture"）。
6. 把胶片写成实拍（"shot on 70mm film"）→ 写 "70mm film simulation texture"，不假装物理胶片。
7. 提示词里写导演名（"X's style"）→ 名字只是内部检索标签，交付前转成具体视觉特征。
8. 引用不存在的图（未上传就写 `{{Image 3}}`）→ 没有真实参考就删掉所有资产编号与继承措辞。
9. 风格锁定后想换画风 → 锁定即冻结，换风格=回 P1。
10. 情绪曲线全程高能无呼吸区 → 8–14 个节点，至少一个真呼吸区，不许凭空造释放点。
11. 跳角色批次（上游没确认就写下游状态）→ 按依赖批次解锁；血缘/变异/换装/受伤/年龄只在基础角色锁定后。
12. 打斗镜头写"两人开始打" → 先填镜头契约，定 A/B 侧与三个空间锚点，再编排脊柱与物理闭环。
13. 一次要五次确认想一把跑完 → 每轮只展示需要确认的那一步，只有真确认才开下一闸。
14. 把确认图当草稿重新生成 → 确认即冻结并被下游依赖，重生成作废全部下游。
15. 把"镜头性格"写进视频提示词（想要 anamorphic），镜头逐镜漂移 → 光学性格烤进场景板；视频提示词里连"no flare"都不能写——点名 flare 会召唤 flare。
16. 夜景压不暗、模型总给黄昏 → 把黑暗烤进板（降 2–3 档、压死黑、一条冷轮廓光）＋裁掉天空。
17. 把新状态覆盖到旧资产上（换装/受伤用同一张图）→ 新状态＝新资产＋新名，旧资产保留，覆盖会夺走此前所有镜头的参考。
18. 冷色画面被拉暖、"no yellow" 无效 → 用正向"颜色宪法句"；参考图里裁不掉的发光物写"it is switched off in this film"；按阴影偏向选胶片。
19. 楼梯消失、人物一跃而上；走路滑动漂浮 → 把上楼写成物理＋点名"必须存在的开口物"；加步态锁；并排写"shoulder to shoulder on the same depth line"；跨镜摄影机速度一致。
20. 打斗分段生成总卡顿、剪辑救不回 → 帧链（第 N 段末帧＝N+1 段首帧）＋hero 镜单镜一镜到底、逐秒时间线、明禁慢动作；每个动作命名并给矢量。
21. 不做剧本体检就生成，中途才发现某场戏不成立 → 先跑五要素引擎找唯一最弱点与三层修法，猎"惰性反转"；只诊断不改戏。
22. 几十个镜头里脸、声音、座位、眼线全漂 → 声音圣经（每角色一个 VOICE LOCK 块原样粘贴）＋资产场景后缀＋逐段节拍计时＋眼线单列一块。
23. 景别与透视漂移（广角感时有时无）→ 按内容类型选镜头（视场角锚点 8/18/29/47/84/107°）；同节拍不混不兼容内容类别；写镜头一致性声明。
24. 人物瞬移、换位或机位跳屋 → 每场戏开场仪式：一秒固定站位宽景主镜＋GEO 空间图＋罗盘句（永不越 180° 线）。
25. 一个镜头磨十几版越磨越差 → 十到十五次规则：过了就不是措辞问题，换镜头；一次只改一件事并全程记录。
26. 唱/说唱段口型对不上或被版权检查拦截 → 先唱后演：终混切 12 秒块、做黑画面视频文件、设置里关掉生成音频；再写硬唇形锁与"嘴的所有权"。
27. 运动物件像"贴纸"、表面发死、笔触被压平 → 运动物件给干净立体质感；厚笔触留给环境；混合美学要有"分权声明"。
28. 手绘/风格化环境发平发闷没体积、换镜不像同一部片 → 切金色时刻侧逆光＋长而锐的影子；全片用同一条光线措辞逐镜原样复用。
29. 静态设定板撑不起跨代一致性、角色被模型现编 → 动画线用 360° 转身视频（转身/表情/声音）作角色主参考；每个会动的资产先过视频测试。

## 仓库布局

```text
omniailab-ai-director/
├── GUIDE.md                     # 主调度：P0→P6 主干、闸门、子技能映射、模型口径
├── VERSION                      # 版本号
├── openai.yaml                  # 接口元数据（display_name / 默认提示词 / 隐式调用）
├── LICENSE                      # MIT
├── README.md                    # 简体中文
├── README_EN.md                 # 英文（本文件配套主文档）
├── references/                  # 规范层：四子技能＋全部挂载层＋词典（共 43 份规范文档）
│   ├── ACTING/EMOTION/LIRA/CINEDANCE GUIDE.md
│   ├── STYLE/AESTHETICS/COMBAT/BLOCKING/PROMPT-DOCTRINE/ASSET-SYSTEM/
│   │   SCENE-ENGINE/FILM-ART/OPTICS/FEATURE-PRODUCTION/MUSIC-SCENE/
│   │   ANIMATION/DOCUMENTARY/CHANNEL-SELECT/PROMO/ONBOARDING/MOTION-STUDIO GUIDE.md
│   ├── motion/                  # 动效工作室规则七份（工作流/共创/审美/声音/卡点/终检/剪映导出）
│   ├── promo/                   # 14 个宣传片方向（78 个方向文件）
│   ├── film-art/                # 电影艺术知识文件 30 个（总纲/卡索引/术语/精华/15 域手册/书库与审计）
│   ├── story_bible.md / emotion_curve.md / creative_baseline.md
│   ├── character_assets.md / prop_assets.md / scene_assets.md
│   ├── storyboard.md / video_prompts.md / omniailab_production.md
│   └── director-styles.md / photo-styles.md / capture-films.md / print-films.md 等
└── examples/                    # 成品层：可直接照抄
    ├── floor17_script.md        # 样例剧本《17楼》（30 秒悬疑短片，仅按需使用）
    ├── aesthetics/              # A01–A07 七套美学现成提示词
    ├── case-studies/            # 六个商业级 AI 影视案例＋README 阶段索引
    ├── documentary/             # 七套纪实提示词模板
    ├── director-presets/        # 20 位导演预设
    ├── camera-light/            # 机位布光索引（五维坐标＋33 套布光＋四路调度表）
    ├── motion/                  # 动效工作室资产（157 张镜头卡＋工程模板＋154 份音效，638 文件）
    ├── promo-cases/             # 七条真实宣传片样例（按子方向分目录）
    └── images/                  # 49 张案例配图＋INDEX.md（关键词→图反查），约 2.4 MB
```

口诀：规范在 `references/`，可照抄的成品在 `examples/case-studies/`，看得见的样子在 `examples/images/`；问"这句怎么写"先取成品块，问"那是什么样"先看配图，问"某商业短片方向怎么写"先取 `examples/promo-cases/`，问"这镜用什么机位光"先查 `examples/camera-light/`。

## 交付物

全流程跑完得到：1）最终 MP4；2）全部分镜首帧图（打包）；3）全部视频片段（打包）；4）OmniAiLab 画布项目链接；5）成片质检报告；6）项目资产包（角色/道具/场景图＋全部提示词文档）。

## FAQ

- 想中途换画风？回 P1，下游资产随之作废，所以画风在 P1 定死。
- 一直要确认、能不能一把跑完？闸门是防返工机制不是流程装饰；每个确认点都压着一批依赖交付物，跳过会把错误放大进下一阶段。
- 能只用一部分吗？可以，说 "images only"/"blocking only"/"fight choreography only" 等，见 `omniailab-layers-detail.md` 的调度速查表，跳过全流程。
- 生成必须在 OmniAiLab 上吗？子技能只管"怎么描述"（提示词构建与模型选型）；实际生成在 OmniAiLab 画布完成。也可在外部平台生成，但模型名要与本口径对齐。
- 中途能改剧本吗？只能改不改变资产的细节；角色、场景、结局一变，此前资产必须重做。
- 不想要美学提案能跳过吗？可以，回 "no need" 继续常规取型；没有匹配时它会明说而不硬套。

## 推荐工具与系统要求

本 Skill 是纯文本规范与提示词体系，不部署本地服务、不耗本地算力——全部图像/视频生成发生在 OmniAiLab 云端画布。模型越强越不容易在长流程（P0→P6、几十条生成指令）中丢上下文或漏闸；≥64K 上下文的推理模型可完成全流程，但每闸要复核；轻量模型不建议跑全流程（P0A 十项解析最容易丢项）。（2026-12 口径：优先最新一代如 GPT-5.6 / DeepSeek V4；模型迭代快，本 Skill 只规定"怎么做"不绑定"用谁"。）

| 工具 | 最擅长 |
|---|---|
| Codex（推荐） | 跑全 P0→P6：工程能力强、可直接读写项目文件、批量处理资产清单与脚本化输出 |
| Claude | 剧本解析、提示词精修、长文档（原生 Skill 支持、长文本改写稳） |
| WorkBuddy | 跑全 P0→P6：会话内读写文件、跑脚本，每阶段输出落盘 |
| OmniAiLab | 跑全 P0→P6：同类聊天客户端，生成统一在 OmniAiLab 画布 |

| 项 | 最低 | 推荐 | 用途 |
|---|---|---|---|
| 聊天客户端 | 能读本地文件的 AI 编程助手（Codex/Claude/WorkBuddy/OmniAiLab 任一） | 同上，Codex 长流程最稳 | 加载 Skill 并逐阶段产出提示词与项目文件 |
| 本地磁盘 | 1 GB 空闲 | 5 GB 以上 | Skill 本体约 3 MB；成片、首帧与资产图按项目存放 |
| 网络 | 可访问 OmniAiLab 与聊天服务 | 稳定宽带 | 生成、资产下载、仓库同步 |
| 浏览器 | 近两年 Chrome/Edge | 最新版 | 在 OmniAiLab 画布跑生成 |
| 生成算力 | 无需本地 GPU | — | 全部生成在 OmniAiLab 云端 |
| 可选本地软件 | — | 三维预演、合成与动效、位图精修、程序化/实时视觉工具 | 仅项目需要时；本 Skill 只产出规范与提示词 |

不需要：本地模型、向量数据库、任何 API key、专业 GPU。生成参数在 OmniAiLab 画布按平台当前提供的模型选择。

## 配套操作手册（版本同步硬约束）

- 飞书（主）：<https://zcn03zgas1zl.feishu.cn/wiki/P2fhwADXvil24UkNkDCcw1x2nbA>
- Notion（同内容）：<https://tomatopark.notion.site/3eaa28d2e378800d8b8bee090c32c34d>

每次 Skill 更新（版本号、主干流程、模型口径或子技能接线）必须同步反映到操作手册与两份 README，版本号保持一致。

## 贡献与许可

开源协议 MIT（见 LICENSE），可自由使用、修改与分发（含商业），保留版权与许可声明即可。每份文件页眉页脚保留署名「© OmniAiLab ｜ 开发者：Mochiball」——只标识来源，不附加 MIT 之外的限制。

贡献只收方法、规范与提示词，不引入任何第三方平台依赖（全部生成在 OmniAiLab，须符合既有口径）。新导演预设必须含"反例：最易混淆的最近导演"一节并写机械差异而非形容词差异；新机位布光组合进 `examples/camera-light/` 两个索引文件；新案例为真实成片复盘（成品提示词块＋问题→解法）；新商业短片方向沿用既有结构并保留该方向自己的 `references/`；新美学配方进 `references/aesthetic-recipes.md` 与 `examples/aesthetics/`；勘误直接开 PR/issue。

提交前自检（三项硬要求）：1）每个 .md 以八项 frontmatter 开头、以署名页脚收尾；2）新建/修改的表格在 GitHub 上必须满宽；3）版本号在 GUIDE.md / VERSION / openai.yaml / 两份 README 间保持一致。

使用即视为接受：无任何质量/可用性/适销性保证；OmniAiLab 与第三方费用由用户自负；每张生成图、每段视频、每条音轨与每段文案发布前必须人工复核，内容合规责任在用户；不授予任何第三方商标、品牌、肖像、音乐或素材的许可，真人/品牌标识/受版权音乐素材须自行清权；案例库方法为从公开复盘提炼并中文重写，只取方法不逐字复用，权利方认为使用不当可经 issue 联系；作者与维护者对使用造成的任何损失不承担责任。

出品：OmniAiLab（omniailabx.com）；开发者：Mochiball；案例库方法提炼自多个商业级 AI 影视项目的公开复盘，只取方法不逐字复用，署名统一归 OmniAiLab；本 Skill 只用 OmniAiLab 自身平台能力，不引入第三方平台依赖。
