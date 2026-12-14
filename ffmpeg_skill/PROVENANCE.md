# Provenance
Adapted 2026-12-10 from kajisho5/ffmpeg-skill @ b94e605 (MIT, LICENSE kept).
Copied: SKILL.md, scripts/, references/, PRIVACY.md. Not copied: demos/benchmarks/site/mcp/npm installer (never run npx ffmpeg-skill).
Audit: Python stdlib only; grep of scripts/ found no network/telemetry/credential code; PRIVACY.md states no collection, usage log off by default (FFMPEG_SKILL_USAGE_LOG unset = nothing recorded — keep unset).
Local rules: captions transcribe via ~/workspace/tools/faster-whisper (already installed), not a new engine; caption styling still follows caption_craft; loudness/color judgment still video_sound_mix/video_color_grade — this skill is the typed-tool execution layer.
Verified: probe.py + cut.py on synthetic 4s clip, lossless cut 2.067s verified=true.
