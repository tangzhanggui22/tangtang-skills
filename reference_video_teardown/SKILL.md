# Reference Video Teardown

Reverse-engineer how a reference video was made, layer by layer, and turn the findings into an executable remake plan in the user's own style — teardown first, original rewrite second; reference audio/video is never reused as source material (the user's standing rule: learn the style, produce an original).

Work with the tools already on this VM: ffmpeg frame extraction and contact sheets, per-shot frame inspection, whisper transcription, loudness/beat measurement. The upstream rea-video CLI exists (Apache-2.0) but is **not adopted** — if it is ever wanted, it gets its own code review first, per the no-blind-execution rule. This skill is the methodology, run by hand.

## The six questions every teardown answers

1. **How was each shot's base picture made?** Classify every shot into exactly one of 11 classes: 实拍 (live footage) / 影视片段 (film/TV clip) / AI 视频 / 数字人 / 3D 渲染 / 2D 动画 / 定格动画 / 代码模板渲染 / 录屏截图 / 静态图推拉 / 静帧 (still). For live shots, additionally judge AI tampering: face-swap, lip-sync replacement, stylization, outfit/background replacement.
2. **What is layered on top?** The packaging inventory: per-line caption timeline (text, color, outline, highlight words, entrance style), 花字， titles/chapter cards, object-tracking labels, stickers/GIFs, picture-in-picture, layout templates — and which sound effects land exactly on a text pop or sticker appearance.
3. **What is real material?** Two kinds, kept separate: (a) real pixels embedded in the picture (live footage, photos, screenshots, screen recordings, clips playing inside a layout) — a remake must obtain or reshoot these; (b) products, logos, and people *depicted inside* AI/3D shots — a remake needs reference images for these, they are not embedded assets.
4. **How was the sound made?** Voice: human or TTS (which flavor). Music: existing library track or AI-generated — judge from the video's form (a sung-through AI MV is almost certainly an AI song; an ordinary video's BGM is usually library, but AI-workflow videos often use generated BGM — mark 待确认 and state how it could be confirmed). SFX: each effect pinned to the picture event it lands on. Editing: do cuts land on beats?
5. **If live, how was it shot?** Shot scale, camera position, selfie vs tripod, normal/slow/timelapse; key light direction, hardness, ratio, color temperature, fill and rim; lighting scheme in words; color grade family (natural, teal-orange, film, low-key…); cut rhythm (jump cuts, push-in cuts, inserts). AI/3D shots get the same visual description but labeled "for prompt-writing, not a shooting plan."
6. **How would we remake it?** Per generation unit (see below), with a route per shot: reshoot plan (lighting + gear) for live shots, a generation prompt for AI shots, a build spec for code/template shots.

## Evidence discipline (the point of the exercise)

- Every conclusion carries evidence: the frame, timestamp, or measurement it rests on.
- Uncertainty is reported, not smoothed over: write "待确认（倾向 AI 70%）" rather than a fabricated certainty, and state what is missing to decide.
- Signal-level detections (auto SFX candidates, auto shot labels) are low-confidence leads, never findings — they become findings only after a human/agent look at the actual frames.
- The same clip appearing twice (teaser at the open, full at the close) is generated once in the remake plan; note the reuse instead of double-counting.
- One character is one character across all shots: if per-shot descriptions name the same person inconsistently, reconcile in the cast list — the remake fixes ONE reference image per character for every unit.

## Working method

1. **Overview first.** Storyboard contact sheet + audio waveform/loudness overview; form a whole-video impression before judging any single shot.
2. **Segment and classify.** Cut points from frame inspection; classify each shot (Q1), flagging low-confidence and near-tie classifications for a closer look at first/middle/last frames, zooming to per-0.1 s tiles where a boundary or effect is unclear.
3. **Cast, scenes, props.** One entry per recurring character/scene/prop, described precisely enough to reproduce; one visual-style line for the whole piece.
4. **Narrative line.** For each shot, its job: 抓注意 / 交代背景 / 补信息 / 给证据 / 转折 / 给结论 / 引导行动 / 渲染情绪 — one sentence each. Open with the hook: how the first seconds grab, and 2–4 highlight techniques (what, at which second, why it works). The remake keeps this line and replaces the cases/material, not just the faces.
5. **Performance notes** where a person performs: main emotion, intensity, visible expression/action changes, speech tone. For shots whose point is large full-body movement (dance, fights, fitness), note the movement itself, who moves, and whether the backdrop is busy — the remake drives those shots by movement, not by lip-sync.
6. **Packaging and sound layers** per Q2/Q4, with overlay text transcribed exactly (in-picture text that is part of the scene — phone screens, signage, packaging — is recorded separately as scene content, not overlay).
7. **Special moments** when asked (magic reveals, reversals, climaxes, visible mistakes): locate by transcript + overview first, then zoom to the exact frames (initial state → sleight/change instant → reaction). Changes usually happen *before* the reveal and the gasp. Explain in 3–6 steps.

## Output format

Deliver a layered breakdown document (the user's internal working material):

- One-line verdict up front.
- Content & cast: what it is about, characters/scenes, visual style.
- Narrative line (shot jobs in order).
- Shot table: per shot — class, evidence, duration, camera/light/grade notes, overlay and SFX events.
- Sound: voice source, music source (+ confidence), SFX map, beat-cut verdict.
- Real-material list (embedded pixels vs depicted references, kept separate).
- Remake plan organized by **generation unit / shooting session** (not by shot order): per unit, the prompt or shooting plan, the reference images needed, and the cast locks.
- Open questions: every 待确认 with what would settle it.

Report in the user's language. Never paste raw machine JSON into the chat; the user gets the finished breakdown plus a one-line conclusion.

## Fit with the user's other lines

- Feeds the dance line (reference choreography/format study → original rewrite under `ai_dance_video_production`), the prompt library (per-shot prompts of AI shots, labeled as reverse-engineered), and any future short-drama work (format study under `short_drama_preproduction`).
- Sponsored remake tools mentioned upstream (ChatCut, capsule-cinema) are **not** adopted — remakes run on the user's own pipeline.

## Sources and credit

- Shot taxonomy, AI-tampering checks, overlay/audio layer separation, narrative-role analysis, evidence-and-uncertainty discipline, remake-plan structure: adapted from `rea-video` by JuneYaooo (github.com/JuneYaooo/rea-video, Apache-2.0).
- Dropped in adaptation: the rea-video CLI itself (pending its own code review), its sponsor tool recommendations, and its hosted VLM options — this VM's own frame inspection and whisper do the same jobs locally and free.
