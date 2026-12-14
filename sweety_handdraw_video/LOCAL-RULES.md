# Local rules (override SKILL.md)
Adapted 2026-12-10 from threerocks/sweety-handdraw-video @ 0d0187c (MIT; third-party notices kept).
Use: hand-drawn narrated explainers — Stick Dojo style-rotation episodes (手绘线条风), story/poetry narration. Audio-first per-segment narration + stroke-budget drawing is the core increment over animated_short_film/long_form_narrated_video.
- NO cloud TTS: never set VOLC_TTS_API_KEY/GEMINI_API_KEY for scripts/gemini_tts.py or volcano paths. Voice = our existing TTS/ACE-Step narration or user recording + align.py. VoxCPM2 local model (~3.2GB) not installed; do not download without user approval.
- NO hosted asset downloads (scripts/hosted_assets.py, handwriting.py CDN fetch) — use bundled assets/hanzi data and locally generated illustrations only.
- Voice catalog: bundled synthetic voices only if VoxCPM2 ever approved; never import/clone a real person's voice (upstream consent gate aligns with our no-clone rule).
- AI declaration on upload stays mandatory (upstream also requires it).
