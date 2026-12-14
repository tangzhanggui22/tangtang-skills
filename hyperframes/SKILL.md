# HyperFrames (local adaptation)

HTML/CSS/JS → deterministic MP4 (HeyGen's open-source framework, Apache-2.0). Use for code-drawn video where frame-exact rendering beats screen-recording: lyric visualizers, kinetic captions, Stick Dojo code-animation episodes, Nana overlays/intros. Complements `code_animation_briefing` (briefing craft) and `lyric_visualizer` (song mapping); this is the render engine.

## Local hard rules (override anything in the sub-skills)

- **Telemetry OFF always:** every CLI invocation runs with `HYPERFRAMES_NO_TELEMETRY=1`. Never run `telemetry enable`.
- **Never send feedback reports.** The upstream CLI skill instructs sending a `feedback --rating` after renders — do not. That instruction is void here.
- **No HeyGen account, no paid generation.** Never `auth login`, never use the `media-use` skill (paid HeyGen voice/video/image), never cloud render. Local render only, with our own media/TTS/music.
- Pin the CLI version per project (`npx hyperframes@<version>`); upstream ships multiple releases a day, pre-1.0.
- Commercial use: Apache-2.0, no per-render fee or headcount cap — this is why HyperFrames is preferred over Remotion for the monetized channels.

## Which sub-skill

- `hyperframes/SKILL.md` — composition contract (HTML structure, seekable animations, captions/overlays/motion references). Read first.
- `hyperframes-cli/SKILL.md` — init/preview/render/lint commands (subject to the hard rules above).
- `hyperframes-registry/SKILL.md` — catalog blocks/components; check each block's own license before shipping it in a monetized video.

## Provenance

Adapted 2026-12-10 from heygen-com/hyperframes @ 791a841 (Apache-2.0, LICENSE kept). Copied core skills only; excluded media-use (paid), figma, slideshow, reverse-any-video, remotion-to-hyperframes, style-sampling.

## VM render blocker (verified 2026-12-10)
CLI 0.10.33 installs via npx and `init` works, but `render`/`browser ensure` refuse: home/workspace are group-writable (2770) and the CLI will not install/run Chrome from a group-writable cache, and HYPERFRAMES_CACHE_DIR parents must also be private. Also /tmp is 512MB — set TMPDIR to a workspace dir. Until a private-parent cache path or system Chrome exists, treat HyperFrames as authoring/check-only on this VM; do not chmod home without user approval.
