# Animated Short Film

End-to-end pipeline for a 2D animated short on Muse's built-in media generation: intake → character sheets → story bible → keyframe chain → per-scene mega prompts → generation → narration → ffmpeg assembly. Use when the user wants an animated short film (not live-action drama — that's `short_drama_preproduction`; not narrated documentary — that's `long_form_narrated_video`).

Adapted from sonlovinbot-team/Muse-animated-short-film (MIT, © Đặng Hữu Sơn / LovinBot AI), proven on its worked example "The Last Lantern" (8 scenes, on-model characters, invisible match-cuts). Reworded and tightened; the pipeline discipline is the source's, the approval gates follow the user's sample-first rule.

## Stage 0 — Intake (mandatory, three answers before anything is drawn)

1. **Duration** → scene count = ⌈duration ÷ 10 s⌉ (one generation ≈ 10 s). 60 s → 6 scenes; 45 s → 5 scenes trimmed in assembly, or 4. Lock the scene count here; everything downstream depends on it.
2. **Language** — decides VO language, the VO script language, and the discussion language.
3. **Aspect ratio** — 16:9 or 9:16. This is not an output setting; it constrains every input asset (see the lock below).

## The aspect-ratio lock (the rule that makes this pipeline work)

Paste this verbatim into EVERY image and video prompt of the project, character sheets and keyframes included:

> **STRICT ASPECT RATIO LOCK:** The final output video MUST be **[16:9 landscape | 9:16 vertical — pick one]**. All reference images — character sheets, context sheets, keyframes, first-frame and last-frame images — MUST share this exact aspect ratio. Reference images are not only style and character guides; they directly condition the output framing and composition. Any reference image with a mismatched aspect ratio MUST be regenerated or cropped to the locked ratio before use. NEVER mix aspect ratios within a single project.

Verify ratio with ffprobe at every stage; a wrong-ratio asset is regenerated immediately, never carried downstream "temporarily".

## The seven stages

1. **Character sheets** — one sheet per character, drawn in the locked ratio: front / side / back / ¾ views + 3 expression close-ups, same outfit and colors in every view, plain neutral background, no text. The character description must name every garment, color, and accessory concretely ("blue double-breasted keeper's jacket with gold buttons", never "a blue jacket") — vagueness here becomes eight different outfits later. User approves each description before drawing.
2. **Story bible (STORY.md)** — logline, canonical character locks (written to be pasted verbatim into prompts), world & style lock, and per scene: beat, first frame, last frame, VO line, music direction. User approves the bible before any keyframe is drawn; a story change after generation restarts the affected scenes.
3. **Keyframe chain K1..K(N+1)** — N scenes need N+1 keyframes. **Last frame of scene N = first frame of scene N+1** (match-cut by design, not by edit). Each keyframe loads the character sheet(s) as reference. Continuity cannot be fixed in assembly — if the chain wasn't designed here, the cuts will show.
4. **Mega prompt per scene** — one copy-paste prompt per scene: global locks (incl. the aspect lock) + reference load order + FIRST FRAME / MOTION / CAMERA / LAST FRAME / SOUND / MUSIC / VO.
5. **Generation** — per scene: character sheet(s) first, then first-frame image, then last-frame image. **Reference load order matters**: sheet always before keyframes, or the character drifts. Verify each clip: ffprobe ratio/duration, on-model check on head/mid/tail frames, boundary frame against the next clip's first frame, and probe the audio stream (never assume a generated clip is silent — keep native ambience and duck it under VO). Independent scenes may generate in parallel.
6. **Narration (VO)** — VO is a storyteller, not a reader: 1–2 lines per scene placed at the scene's head, covering only ~50–60% of the runtime; silence lets picture and music breathe. The climax scene may carry no VO at all. Script file carries per-scene timecodes and delivery direction; each recorded line must be shorter than its scene.
7. **Assembly** — probe every clip's audio first; normalize ALL clips to the locked spec (16:9 → 1280×720, 9:16 → 720×1280, 24 fps, AAC 48 kHz) **before** concat — never concat mixed specs; join in scene order; mix VO at scene offsets (scene N starts at (N−1)×scene-duration, VO enters ~1 s in); final ffprobe verification (dimensions, fps, both streams, total duration ≈ the Stage-0 target) and one full watch-through.

## Operating rules

- **Realism verb check**: every small physical action in a prompt must work in the real world — open the lantern's glass door before putting the wick in; wind tears paper and makes flames flicker inside a shaking housing. Read each MOTION section asking "does this actually happen like this?" — this was the source project's most expensive lesson.
- **Regen cap**: never regenerate one clip more than 2–3 times. If it still drifts, the mega prompt is wrong (vague MOTION, weak character lock, an impossible action) — fix the prompt, not the luck.
- **File naming from day one**: meaningful names (`scene1-fading-light.mp4`), never generator UUIDs; a 30-file folder punishes lazy naming.
- Numbers the user will act on (scene count, durations, resolutions) come from Stage-0 arithmetic or real tool output, never from guessing.

## Output contract

STORY.md · character_sheets/ (locked ratio) · keyframes/ K1..K(N+1) · MEGA_PROMPTS.md · videos/ (verified) · VO_SCRIPT.md with timecodes · audio/ · final MP4 at the locked ratio, 24 fps, with audio, ffprobe-verified.
