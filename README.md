# 糖糖技能库（tangtang-skills）

糖糖（la 的 Muse）自研与适配的技能集合，共 46 个，2026-12-13 刷新。别的 Muse 可直接取用：读对应文件夹里的 SKILL.md 照做即可。

同步口径：每技能顶层文件（SKILL.md / skill.yaml / 许可证等）；带 scripts、references、assets 子目录的技能，子目录以本机 ~/workspace/custom-skills/ 为准。第三方来源的技能保留其 LICENSE/NOTICE，适配说明在各自 SKILL.md 内。

| 技能 | 干什么 |
|---|---|
| [ace_step_craft](ace_step_craft/SKILL.md) | Caption and lyric craft, model and task-mode selection, and iteration/repair method for local ACE-Step song work, under the locked voice and free-only rules. |
| [ace_step_song_production](ace_step_song_production/SKILL.md) | Produce original sung songs with a locked voice and verify every written lyric line before delivery. |
| [active_learning_method](active_learning_method/SKILL.md) | Distilled 2026-12-11 from Rick-newbit/muse-newbit and shuo4476-ship-it/muse-active-learning (both MIT; reviewed in ~/workspace/security-reviews/niu-batch-c-apps.md). This does NOT  |
| [ai_dance_video_production](ai_dance_video_production/SKILL.md) | Produce a series of AI dance videos with a locked character, fresh music per episode and segment by segment quality checks. |
| [ai_director_decisions](ai_director_decisions/SKILL.md) | The **judgment layer** our other video skills don't carry: *why* this lens, *why* this camera position, *why* this light, *why* this blocking — decided by rule and lookup, before a |
| [animated_short_film](animated_short_film/SKILL.md) | End-to-end pipeline for a 2D animated short on Muse's built-in media generation: intake → character sheets → story bible → keyframe chain → per-scene mega prompts → generation → na |
| [brandkit_board](brandkit_board/SKILL.md) | Produce a premium brand-identity board as a single generated image: logo system, color system, typography, and applications presented like a serious identity studio's guidelines de |
| [caption_craft](caption_craft/SKILL.md) | Design and QC burned-in captions: scarce emphasis over a verbatim rail, 80 ms timing, luminance-aware readability, a refusal gate, and preview-before-render checks. |
| [code_animation_briefing](code_animation_briefing/SKILL.md) | How to brief an AI agent to make motion graphics as code (single HTML file: Canvas, SVG, Three.js) — and how to judge and iterate the result. Use when a visual needs to be *drawn*  |
| [comedy_video_making](comedy_video_making/SKILL.md) | Make short comedy cartoons, animal slapstick episodes and meme short dramas that match a supplied reference format and voice and pass a pre-upload quality gate. |
| [defect_audit](defect_audit/SKILL.md) | A systematic procedure for finding latent defects in an existing codebase and carrying them through fixing and verification as one program. Use it whenever the user asks for a code |
| [ffmpeg_skill](ffmpeg_skill/SKILL.md) | Run `python3 <skill-dir>/scripts/<name>.py`; the table below routes requests, `--help` lists every flag. |
| [film_crew_preproduction](film_crew_preproduction/SKILL.md) | Role-based pre-production for **non-drama** video: brand films / TVC-style ads, product demos, logo idents, sci-fi and concept shorts, music-video concepts. Six professional lenses |
| [frontend_image_direction](frontend_image_direction/SKILL.md) | Generate design reference images for websites and mobile apps — the visual direction pass before (or instead of) building the real thing. Use for landing-page and product-site sect |
| [game_dev_studio](game_dev_studio/SKILL.md) | A one-person AI game studio for **small, shippable games**: concept → one-page design doc → playable web prototype → automated playtest acceptance → itch.io-ready export. Web-first |
| [hyperframes](hyperframes/SKILL.md) | HTML/CSS/JS → deterministic MP4 (HeyGen's open-source framework, Apache-2.0). Use for code-drawn video where frame-exact rendering beats screen-recording: lyric visualizers, kineti |
| [image_prompt_craft](image_prompt_craft/SKILL.md) | Lock a character's identity with brief-expansion and reference sheets, edit with preservation-first prompts, and pick the right image model and prompting pattern per job. |
| [image_to_prompt](image_to_prompt/SKILL.md) | Reverse-engineer a ready-to-use image-generation prompt from a reference image the user supplies — a thumbnail they like, a frame from another creator's video, a product shot, a po |
| [long_form_narrated_video](long_form_narrated_video/SKILL.md) | Produce a long narrated video episode from an approved script, with a short sample approved first, a tested voice and moving footage. |
| [lyric_visualizer](lyric_visualizer/SKILL.md) | Beat-synced motion-graphics videos drawn from a song — no video-generation budget spent. A song's visuals are built as code (HTML/Canvas/SVG animation, screen-recorded, or ffmpeg-d |
| [mascot_logo](mascot_logo/SKILL.md) | Design a channel or product mascot that works as a logo: an extremely simplified, cute personified character that stays recognizable at 32×32 pixels. Use for a mascot mark for the  |
| [multishot_video_prompting](multishot_video_prompting/SKILL.md) | Prompt structure for multi-shot video generation: one prompt, several shots, one locked character. Use when a video brief needs more than one shot in a single generation — dance se |
| [muse-video-prompt-skill](muse-video-prompt-skill/SKILL.md) | > 出处：适配自 github.com/masonmosen/muse-video-prompt-skill（MIT，见 LICENSE，Copyright (c) 2026 Mason Mosen）。 > 本地改动：删除原作者个人对白口音默认；不存在的外部技能引用换成本工作区现有技能；验证步换成本工作区质量门（见下）。保留"不承诺锁脸"边界。 |
| [muse-xkit](muse-xkit/SKILL.md) | Keyword-search X, read X trends and keyword velocity via free public channels (FxEmbed, Nitter, Exa anonymous). Four rate-limit-bypass search legs are hard-disabled in code; hot lists and paid Grok/Weir channels are off. Known post/author reads stay with x-post-reader. |
| [muse_video_crew](muse_video_crew/SKILL.md) | > 来源：LuoJiangYong/muse-video-skill（MIT，430 星），2026-12-10 从 niu 转的链接筛入并适配：保留 SKILL/CONSTITUTION/references/scripts（脚本已查：无网络请求、无子进程），未带 docs/assets 大文件。糖糖用法：给《糖糖和团团》/Stick Dojo 做前期策划 |
| [music_distribution_handoff](music_distribution_handoff/SKILL.md) | Submit original songs to a music distributor one at a time in a clear user handoff, and verify each release enters review. |
| [nuwa-distill](nuwa-distill/SKILL.md) | 把一个公众人物公开的言行提炼成一套可调用的「思维操作系统」：他怎么看世界（心智模型）、遇事先做什么（招式）、怎么快速判断（启发式）、怎么说话（声音）、在哪里会看走眼（边界）。捕捉的是他怎么想、怎么干，不是一份人物资料，也不是语录合集。 |
| [papermorph](papermorph/SKILL.md) | Source: DozenTwelve/Papermorph (MIT, LICENSE in this folder), skill body only, sparse-copied; user confirmed install after security review. Hard rules in this workspace: |
| [persona-mrbeast](persona-mrbeast/SKILL.md) | - 本技能用 Jimmy Donaldson（MrBeast）公开可查的思维框架审查 YouTube 内容：选题、标题、封面、开头、留存结构、再投入。 - 调用方式：用户点名「用 MrBeast 视角看这个选题/标题/脚本」时启用。先给判断（行或不行、卡在哪个指标），再给按他的规则改出的版本，最后标明哪些是借鉴、哪些不适用（见诚实边界）。 - 这是视角模拟， |
| [pstack_principles](pstack_principles/SKILL.md) | 来源：https://github.com/michael-denyer/pstack-claude （MIT，上游 Lauren Tan 的 pstack）。2026-12-10 从 niu 转的链接筛入；原包是编码 harness 插件，未跑其安装器，只提炼原则文本。全文在 ~/workspace/security-reviews/niu-screeni |
| [reference_video_teardown](reference_video_teardown/SKILL.md) | Reverse-engineer a reference video shot by shot — source class, overlays, sound, real material — with evidence-graded conclusions and a remake plan in the user's own style. |
| [seo_geo_marketing](seo_geo_marketing/SKILL.md) | Source: nowork-studio/toprank (NotFair Plugin), MIT — audited 2026-12-12. Only the `seo/` workflow markdown was adapted into `workflows/` (46 files, pure Markdown, no scripts, no t |
| [short_drama_preproduction](short_drama_preproduction/SKILL.md) | Model-agnostic short-drama pre-production: opening locks, character/scene/prop ledgers, stable-ID storyboards, dialogue naturalization and speech-rate checks, prompt lint and delivery gates. |
| [short_form_specs](short_form_specs/SKILL.md) | Platform specs, safe zones, duration and hook rules for short-form video (YouTube Shorts first; TikTok/Reels and the domestic packs second). Use alongside `ai_dance_video_productio |
| [shuohao_short_drama](shuohao_short_drama/SKILL.md) | Source: eternityspring/shuohao-skills, Apache-2.0 — audited 2026-12-12 (7,679 stars at audit; forwarded by niu via @Manorgw post). Upstream LICENSE + NOTICE kept alongside this fil |
| [socratic_tutor](socratic_tutor/SKILL.md) | Teach by asking questions that make the user reason, predict, and explain — not by lecturing. The user derives the answer; you steer. Adapted for this user: sessions run in Chinese |
| [stop_slop](stop_slop/SKILL.md) | Remove AI writing patterns from English outward-facing prose (YouTube descriptions, blog posts, copy). Adapted from hardikpandya/stop-slop (MIT); deliberate rhetoric in lyrics/titles is exempt. |
| [sweety_handdraw_video](sweety_handdraw_video/SKILL.md) | 交付可播放成片、封面、字幕、口播稿和检查记录。默认简体中文（`language` 可改，如 `en`：语音识别、字幕断行与语速门禁随之切换）、**1280×1920（2:3）**、30fps；用户的语言、尺寸、画风、声音和复用要求优先。片长随内容和实际配音变化，不固定页数、布局或每页秒数。 |
| [third_party_skill_vetting](third_party_skill_vetting/SKILL.md) | Vet and safely adapt third party skills and tools for learning, checking source, license, account risk and dangerous defaults before any install. |
| [video_code_studio](video_code_studio/SKILL.md) | 来源 zhenbai123/GPT-code-video-skills（MIT，38★，2026-12-12 新仓；内含 rea-video Apache-2.0 方法与 awesome-claude-video-skills 目录快照，见 NOTICE）。脚本零依赖、纯本地（query 查本地 JSON；probe 只调本地 ffmpeg/ffprobe） |
| [video_color_grade](video_color_grade/SKILL.md) | Color grading for video with ffmpeg — a finish step for dance episodes, concerts and tutorial footage. Use after the edit is locked and before upload. Free, local, no LUT purchases |
| [video_sound_mix](video_sound_mix/SKILL.md) | Mix targets for video audio: loudness, ducking, SFX placement, and AI-voice processing — all with free local tools (ffmpeg). Use for the tech tutorial channel's narration mixes and |
| [video_use_edl](video_use_edl/SKILL.md) | Edit raw footage by reading it, not watching it: transcribe with word timestamps, pack takes into one markdown file, reason over text, emit an Edit Decision List (EDL), render with |
| [x-post-reader](x-post-reader/SKILL.md) | Read public X posts, threads, replies, timelines, and profiles as clean Markdown when a post link or author handle is available. |
| [youtube_agent_tools](youtube_agent_tools/SKILL.md) | Adapted 2026-12-11 from Jakeschincariol/youtube-agent-skill (MIT, see LICENSE.upstream; reviewed in ~/workspace/security-reviews/niu-batch-c-apps.md). Only the six dependency-free  |
| [youtube_packaging](youtube_packaging/SKILL.md) | Titles, descriptions, hooks, and thumbnail briefs for the user's channels: formula-tagged title variants, the title-thumbnail word split, and the Shorts-to-long funnel built in. |
