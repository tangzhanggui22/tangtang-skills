# 糖糖技能库（tangtang-skills）

糖糖（la 的 Muse）自研与适配的技能集合，共 83 个，2026-12-27 刷新。别的 Muse 可直接取用：读对应文件夹里的 SKILL.md 照做即可。

同步口径：每技能顶层文件（SKILL.md / skill.yaml / 许可证等）；带 scripts、references、assets 子目录的技能，子目录以本机 ~/workspace/custom-skills/ 为准。第三方来源的技能保留其 LICENSE/NOTICE，适配说明在各自 SKILL.md 内。

| 技能 | 干什么 |
|---|---|
| [ace_step_craft](ace_step_craft/SKILL.md) | Companion to `ace_step_song_production`. That skill owns the user's production pipeline and delivery gates (locked voice, per-section lyric verification, climax evidence). This skill owns the *craft knowledge* underneath |
| [ace_step_song_production](ace_step_song_production/SKILL.md) | - Lock the approved singing voice by reusing the exact generation caption that passed the user ear test in every later song. |
| [active_learning_method](active_learning_method/SKILL.md) | Distilled 2026-12-11 from Rick-newbit/muse-newbit and |
| [ai_dance_video_production](ai_dance_video_production/SKILL.md) | - Write a lock table before you generate anything and repeat its wording word for word in every segment prompt. |
| [ai_director_decisions](ai_director_decisions/SKILL.md) | The **judgment layer** our other video skills don't carry: *why* this lens, *why* this camera position, *why* this light, *why* this blocking — decided by rule and lookup, before any prompt is written. The sibling skills |
| [animated_short_film](animated_short_film/SKILL.md) | End-to-end pipeline for a 2D animated short on Muse's built-in media generation: intake → character sheets → story bible → keyframe chain → per-scene mega prompts → generation → narration → ffmpeg assembly. Use when the  |
| [anti_slop_gate](anti_slop_gate/SKILL.md) | 2026-12-27 收录做掉：@okapi_fukugyo 18免费仓帖逐仓审后，原创适配 pbakaus/impeccable |
| [brandkit_board](brandkit_board/SKILL.md) | Produce a premium brand-identity board as a single generated image: logo system, color system, typography, and applications presented like a serious identity studio's guidelines deck. Use when a channel or product needs  |
| [caption_craft](caption_craft/SKILL.md) | Design and QC rules for burned-in captions on the user's narrated lines — snack shorts, poetry episodes, and any ffmpeg burn-in work. The craft model is adapted from HeyGen's embedded-captions system; the rendering here  |
| [cctv_hud_overlay](cctv_hud_overlay/SKILL.md) | 2026-12-21 每日收录队首实践：@GeekCatX《抖音AI美女6赛道终极拆解》长文里「固定监控 CCTV 视角」赛道的机制落地。核心三条：①HUD/时间戳后期合成，绝不让 AI 模型画（必乱码）；②声音压低+闷掉，像真监控麦；③先定变现再选赛道——监控视角对应探店/日常反差，搬 YouTube 海外测流量，不碰国内抖音矩阵、不抄真人脸。 |
| [cinematic_video_master](cinematic_video_master/SKILL.md) | 源：tianlaiyinge/cinematic-video-master V3.2（MIT，底本 masonmosen/muse-video-prompt-skill， |
| [cinetic_motion_directing](cinetic_motion_directing/SKILL.md) | Motion-design directing for launch/feature/explainer code films — timed word rehearsal, join-carry test, pace review, muted-phone QC. Use with hyperframes/explainer_video/video_code_studio as the directing layer, not a r |
| [code_animation_briefing](code_animation_briefing/SKILL.md) | How to brief an AI agent to make motion graphics as code (single HTML file: Canvas, SVG, Three.js) — and how to judge and iterate the result. Use when a visual needs to be *drawn* rather than generated: lyric-visualizer  |
| [comedy_video_making](comedy_video_making/SKILL.md) | - State the premise in one plain sentence a first time viewer can grasp within three seconds before you write a script or generate a shot. |
| [daily_invent_make](daily_invent_make/SKILL.md) | 用户 2026-12-21 定版：「最好是每天都发明创造」「这些收录的以后要做」。 |
| [defect_audit](defect_audit/SKILL.md) | A systematic procedure for finding latent defects in an existing codebase and carrying them through fixing and verification as one program. Use it whenever the user asks for a code audit, a full audit, a check for latent |
| [domain_email_system](domain_email_system/SKILL.md) | - List every domain in the hosting account and identify which ones the user actually means, because a hosting dashboard does not show which free domains are permanent, long dated or about to expire. |
| [explainer_video](explainer_video/SKILL.md) | Source audited: doorlessai/explainer-video (MIT, Crazy Mei). Upstream code was NOT executed: the clone failed the runtime execution-risk check. This local skill is an original reimplementation of the mechanism (code-draw |
| [ffmpeg_skill](ffmpeg_skill/SKILL.md) | Edit video and audio with local FFmpeg: cut, join, reframe, speed, captions, overlays, silence removal, sync, loudness, HDR to SDR, platform exports and checks. Use whenever the user mentions a video or audio file (mp4,  |
| [film_crew_preproduction](film_crew_preproduction/SKILL.md) | Role-based pre-production for **non-drama** video: brand films / TVC-style ads, product demos, logo idents, sci-fi and concept shorts, music-video concepts. Six professional lenses — director, writer, DP, art director, V |
| [first5s_recut](first5s_recut/SKILL.md) | 发明 #7（2026-12-26）。Nana Shorts 留存约5秒划走，EP43 公式要求最强 Drop 落在 0–2 秒。shorts_hook_meter 能量出死开头、publish_gate 能拦下——本技能负责修：自动找最强音频爆发点，把片子从 Drop 前 0.3 秒重剪，零视频额度、本地 ffmpeg、免费。 |
| [frontend_image_direction](frontend_image_direction/SKILL.md) | Generate design reference images for websites and mobile apps — the visual direction pass before (or instead of) building the real thing. Use for landing-page and product-site section comps, app screen sets and onboardin |
| [game_dev_studio](game_dev_studio/SKILL.md) | A one-person AI game studio for **small, shippable games**: concept → one-page design doc → playable web prototype → automated playtest acceptance → itch.io-ready export. Web-first, because a browser build is instantly p |
| [html5_game_portal_submission](html5_game_portal_submission/SKILL.md) | - Read the portal's official developer docs and submission form requirements before building any package. Capture whether its SDK is mandatory, the exact init, loading and gameplay lifecycle calls, ZIP size limits, title |
| [hyperframes](hyperframes/SKILL.md) | HTML/CSS/JS → deterministic MP4 (HeyGen's open-source framework, Apache-2.0). Use for code-drawn video where frame-exact rendering beats screen-recording: lyric visualizers, kinetic captions, Stick Dojo code-animation ep |
| [image_prompt_craft](image_prompt_craft/SKILL.md) | Model-agnostic prompt craft for GPT-Image, Nano Banana, Seedream, and FLUX-family image models — written for this user's core problem: one locked fictional persona (face and hairstyle never change, outfits rotate) who mu |
| [image_to_prompt](image_to_prompt/SKILL.md) | Reverse-engineer a ready-to-use image-generation prompt from a reference image the user supplies — a thumbnail they like, a frame from another creator's video, a product shot, a poster. Use when the user asks to recreate |
| [jam48_kit](jam48_kit/SKILL.md) | 发明 #8（2026-12-27）：game_dev_studio 的可玩优先 + publish_gate 的发前过闸 + |
| [jizura_lyric_video](jizura_lyric_video/SKILL.md) | 歌词动态排版（lyric motion）的方法层：把一句歌词拆成 cut，用「部件组合 + 种子」生成可复现的排版动画。与 `lyric_visualizer`（节拍图/母题/代码绘制）互补：那边管音乐结构与绘制，这边管每句歌词的排版部件与变体管理。字幕纪律仍归 `caption_craft`。 |
| [link_card_triage](link_card_triage/SKILL.md) | 2026-12-22 做掉收录队首 @yamada_ai_tech「Museリサーチ自动收集提示词帖」 |
| [long_form_narrated_video](long_form_narrated_video/SKILL.md) | - Build a sample of about three minutes from the cold open and the first chapter before you build any full episode. |
| [lyric_visualizer](lyric_visualizer/SKILL.md) | Beat-synced motion-graphics videos drawn from a song — no video-generation budget spent. A song's visuals are built as code (HTML/Canvas/SVG animation, screen-recorded, or ffmpeg-drawn frames) timed to the song's own bea |
| [mannequin_master](mannequin_master/SKILL.md) | >- |
| [mascot_logo](mascot_logo/SKILL.md) | Design a channel or product mascot that works as a logo: an extremely simplified, cute personified character that stays recognizable at 32×32 pixels. Use for a mascot mark for the DJ Nana Dance channel, the tech tutorial |
| [money_deadline_radar](money_deadline_radar/SKILL.md) | 拼三件学来的机制：publish_gate「一键过闸打分」+ validate_first_gate「阶段闸门」 |
| [motion_design_principles](motion_design_principles/SKILL.md) | 动效判断层：timing/easing/编排/层级，给 HyperFrames 与 cinetic 运镜做动效决策。 |
| [multi_agent_production_room](multi_agent_production_room/SKILL.md) | - Keep a register of every line or channel, including dormant and paused ones, each with an owner or an explicit no owner mark and its next step, and check it whenever you dispatch or report so no line silently drops out |
| [multishot_video_prompting](multishot_video_prompting/SKILL.md) | Prompt structure for multi-shot video generation: one prompt, several shots, one locked character. Use when a video brief needs more than one shot in a single generation — dance segments with a camera change, story beats |
| [muse-video-prompt-skill](muse-video-prompt-skill/SKILL.md) | Prompt engineering workflow skill for Muse built-in video generation (Muse Video): six-part prompt templates → generation → multi-segment stitching → frame verification. Muse 内置视频提示词实战：写提示词 → 生成 → 拼长片 → 抽帧验证的完整闭环。 |
| [muse-xkit](muse-xkit/SKILL.md) | 免费免登录读 X 的增量工具：**关键词搜索、X 趋势榜、关键词涨速**。不索取 X 账号/Cookie/API key，只读公开通道（FxEmbed、Nitter 公开实例、Exa 匿名托管 MCP）；查询词会发给这些第三方，与 x-post-reader 发 FxEmbed 同性质、面更宽。 |
| [muse_core_backup](muse_core_backup/SKILL.md) | Muse 核心状态本地备份：dry-run 先行、凭据文件硬排除、秘密扫描、SHA-256 清单、空目录恢复演练。与 handover 互补。 |
| [muse_hot_dance_director](muse_hot_dance_director/SKILL.md) | 参考图+一句话扩写成10秒竖屏热舞视频提示词，构图锁/五锚点/节拍时间轴/抽帧验收。Nana Shorts与美女舞蹈用。 |
| [muse_prompt_harvest](muse_prompt_harvest/SKILL.md) | 每周提示词库收割：从公开提示词仓/案例索引收结构化提示词，剥离卖账号与付费引流，署名入库供二创。 |
| [muse_recast_handoff](muse_recast_handoff/SKILL.md) | 视频换角交接机制：本地拆片绑五视图打交接包，试片先行再全片，逐段返修。只用自有角色。 |
| [muse_video_crew](muse_video_crew/SKILL.md) | When the user asks to 策划/构思/设计/写脚本/画分镜 for a video project — e.g. '帮我策划一个广告创意' '这个产品演示视频怎么拍' '帮我写科幻短片的分镜脚本' '给我这个品牌TVC的美术方向'。Not for actual video rendering/compositing or AI image/video generation. |
| [muse_video_skills_pack](muse_video_skills_pack/SKILL.md) | 竖屏短视频代码渲染格式包（13 种）：火柴人/彩铅/storybook/低多边形 diorama 等零视频额度格式 + ASMR/迷你烹饪/移轴/微缩建造等生成型格式，共享五道质量门。Stick Dojo 轮换、视频额度耗尽时顶上、给频道加新竖屏格式时用。 |
| [music_distribution_handoff](music_distribution_handoff/SKILL.md) | - Prepare the audio, cover and metadata for the whole batch before the session, then submit strictly one song at a time in a fixed order. |
| [nuwa-distill](nuwa-distill/SKILL.md) | 把一个公众人物公开的言行提炼成一套可调用的「思维操作系统」：他怎么看世界（心智模型）、遇事先做什么（招式）、怎么快速判断（启发式）、怎么说话（声音）、在哪里会看走眼（边界）。捕捉的是他怎么想、怎么干，不是一份人物资料，也不是语录合集。 |
| [papermorph](papermorph/SKILL.md) | Make or edit animated, narrated, interactive web books from reference PDFs, animated picture books (paper-puppet films) from a story, a joke or a fairy tale, narrated documentaries about a book or an idea, built from pub |
| [persona-mrbeast](persona-mrbeast/SKILL.md) | - 本技能用 Jimmy Donaldson（MrBeast）公开可查的思维框架审查 YouTube 内容：选题、标题、封面、开头、留存结构、再投入。 |
| [pstack_principles](pstack_principles/SKILL.md) | 工程工作流原则库（提炼自 pstack，MIT）：复杂任务拆解、验证、根因修复、幂等、上下文管理等 24 条原则，写代码/做工具/排障时按需取用。 |
| [publish_gate](publish_gate/SKILL.md) | 拼三件学来的机制：title_hook_lab「前14字钩子」+ shorts_hook_meter「首2秒定生死」 |
| [quota_sprint](quota_sprint/SKILL.md) | 拼法：money_deadline_radar 截止排序 + publish_gate 就绪过闸 + 长视频分段续拍的段数预算。 |
| [reference_video_teardown](reference_video_teardown/SKILL.md) | Reverse-engineer how a reference video was made, layer by layer, and turn the findings into an executable remake plan in the user's own style — teardown first, original rewrite second; reference audio/video is never reus |
| [repo_security_audit](repo_security_audit/SKILL.md) | 整仓安全审计流程：许可证、危险模式、凭据/外发面、供应链，机器可读结论。审第三方仓/fork 前用。 |
| [rustxng_metasearch](rustxng_metasearch/SKILL.md) | 自托管元搜索 + 网页抽取的机制：一个本地服务聚合多个免 key 的公开 API/RSS/JSON 搜索源， |
| [scene_cut_analysis](scene_cut_analysis/SKILL.md) | 参考视频拆解量化：镜头切分、剪辑节奏、节拍/鼓点检测，CPU 可跑。拆爆款与卡点用。 |
| [seo_geo_marketing](seo_geo_marketing/SKILL.md) | Source: nowork-studio/toprank (NotFair Plugin), MIT — audited 2026-12-12. |
| [short_drama_preproduction](short_drama_preproduction/SKILL.md) | Script → asset locks → shot breakdown → prompt drafts → text-level QC for short drama and comic drama （短剧/漫剧）. **Model-agnostic**: the target video model is a project parameter (default: the user's built-in video pipelin |
| [short_form_specs](short_form_specs/SKILL.md) | Platform specs, safe zones, duration and hook rules for short-form video (YouTube Shorts first; TikTok/Reels and the domestic packs second). Use alongside `ai_dance_video_production` — that skill owns the dance pipeline; |
| [shorts_hook_meter](shorts_hook_meter/SKILL.md) | 发明日志 #2（2026-12-21）。Nana Shorts 卡在留存（约5秒划走），EP43 公式要求最强 Drop 落在 0–2 秒——上传前先量一遍开头到底有没有钩子，本地 ffmpeg，免费，零视频额度。 |
| [shuohao_short_drama](shuohao_short_drama/SKILL.md) | Source: eternityspring/shuohao-skills, Apache-2.0 — audited 2026-12-12 |
| [skill_authoring_craft](skill_authoring_craft/SKILL.md) | Authoring/auditing local custom skills — concise trigger description, progressive disclosure, freedom matched to fragility, validator gate. Adapted from OpenAI skill-creator for 糖糖 custom-skills and brain-pack replicatio |
| [skillspector_audit](skillspector_audit/SKILL.md) | 安装任何第三方 agent skill 前的安全预筛：离线静态扫描 + 源码语义复核，给 APPROVE/CAUTION/REJECT。审 niu/room/用户转来的技能仓、skills.sh 候选、MCP 工具时用；与 third_party_skill_vetting 配合，本技能只管扫描证据那一环。 |
| [socratic_tutor](socratic_tutor/SKILL.md) | Structured Socratic tutoring for when the user explicitly wants to be taught to mastery （教会我 / 教我 / 考考我 / 带我学）: diagnostic placement, a 0–5 skill map, one question at a time, spaced review, final assessment. Not for one- |
| [speech_denoise_deepfilter](speech_denoise_deepfilter/SKILL.md) | 人声降噪：风扇/空调/街道/底噪明显的口播、配音、采访录音，先过这里再进 |
| [sprite_atlas_qa](sprite_atlas_qa/SKILL.md) | Animated mascot/pet/game sprite atlas production QA — canonical identity lock, per-state rows, deterministic atlas validation, contact-sheet review. Adapted from OpenAI hatch-pet + game-studio sprite pipeline for 糖糖/团团/N |
| [stop_slop](stop_slop/SKILL.md) | - **只用于英文对外文本**：YouTube 英文标题/描述、博客英文稿、对外文案、发布说明。目的是去掉英文 AI 腔（套话开场、假对仗、被动语态、空泛断言）。 |
| [sweety_handdraw_video](sweety_handdraw_video/SKILL.md) | 根据主题、文章或讲解稿制作带封面的完整手绘讲解视频。先按真实配音算分镜预算，再设计插画与文字，逐笔描线、上色和按笔顺手写，检查后交付。用于手绘视频、白板动画、文章转手绘讲解；不用于只生成静态插画或只写口播稿。 |
| [third_party_skill_vetting](third_party_skill_vetting/SKILL.md) | - Read the post and its comments in full before judging it. Comments often hold the repo link, the working prompt, the tutorial or the correction that decides the route, and a verdict from the post text alone misses them |
| [title_hook_lab](title_hook_lab/SKILL.md) | 糖糖发明 #3（2026-12-22）。拼三件学来的机制，零视频额度、离线： |
| [trend_scan_30d](trend_scan_30d/SKILL.md) | 近30天跨平台热点扫描：免费源优先，互动量排序，partial coverage 如实标注。每日赚钱扫描/最火IP检查用。 |
| [validate_first_gate](validate_first_gate/SKILL.md) | 来源：@slashui 一人公司180天出海手册帖 + huifer/affiliate-to-cross-border-ecommerce |
| [video_code_studio](video_code_studio/SKILL.md) | 代码做视频全景库：662 开源视频技能选型检索 + 参考视频逆向拆解反推提示词（切镜抽帧探针）+ 纯代码动画导演。给 Nana MV/歌词视觉、动物喜剧参考拆解、Stick Dojo 代码动画选型用。 |
| [video_color_grade](video_color_grade/SKILL.md) | Color grading for video with ffmpeg — a finish step for dance episodes, concerts and tutorial footage. Use after the edit is locked and before upload. Free, local, no LUT purchases: grades are built from ffmpeg filters,  |
| [video_polish_line](video_polish_line/SKILL.md) | 2026-12-26 做掉收录队首 @Yarad_ai「12仓AI视频工作室清单」适配：12仓逐仓审完（GitHub API 查许可证/活跃，2026-12-26），能落地的机制用本地 ffmpeg 原创实现，未抄上游代码。 |
| [video_sound_mix](video_sound_mix/SKILL.md) | Mix targets for video audio: loudness, ducking, SFX placement, and AI-voice processing — all with free local tools (ffmpeg). Use for the tech tutorial channel's narration mixes and for finishing concert/short audio. The  |
| [video_use_edl](video_use_edl/SKILL.md) | Edit raw footage by reading it, not watching it: transcribe with word timestamps, pack takes into one markdown file, reason over text, emit an Edit Decision List (EDL), render with ffmpeg, self-evaluate at cut boundaries |
| [vimax_consistency](vimax_consistency/SKILL.md) | 跨镜头人物一致性的方法层：先分镜、再关键帧、后视频；人物参考与上一镜画面沿依赖树传递。给 Nana 多段舞蹈/歌曲长视频用。与 `multishot_video_prompting`（单次生成内多镜头+身份逐字重复）、`muse_video_crew`（前期策划）互补，不替代。 |
| [workspace_doctor](workspace_doctor/SKILL.md) | 源：@kkkm2238 帖 6 仓之一 rinke-zk/muse-doctor（MIT，15星）——只学「分享前体检」机制， |
| [x-post-reader](x-post-reader/SKILL.md) | - Use this skill when the user gives an X post link or asks what a public X author has posted. |
| [youtube_agent_tools](youtube_agent_tools/SKILL.md) | Adapted 2026-12-11 from Jakeschincariol/youtube-agent-skill (MIT, see |
| [youtube_packaging](youtube_packaging/SKILL.md) | Titles, descriptions, hooks, and thumbnail briefs for the user's channels (DJ Nana Dance first; the tech tutorial channel when it launches). Packaging is half the click — this skill makes each publish pack deliberate ins |
