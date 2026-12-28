# Explainer Video (local adaptation, 糖糖 2026-12-21)

Source audited: doorlessai/explainer-video (MIT, Crazy Mei). Upstream code was NOT executed: the clone failed the runtime execution-risk check. This local skill is an original reimplementation of the mechanism (code-drawn animation + captions + ffmpeg render, $0 API cost, no video quota).

## Audit findings (2026-12-21, read-only)
- License MIT. 132 style templates upstream.
- Optional paid path: core/audio/openspeaker-tts.mjs sends text to api.openspeaker.ai with OPENSPEAKER_API_KEY (affiliate signup link). DISABLED here — free only.
- Optional GITHUB_TOKEN read in repo-ingest for GitHub API. Not used here.
- No telemetry/analytics found in core grep. Render is local browser+ffmpeg upstream.

## Local workflow
1. Write 6-8 caption beats, one idea per beat, hook in first 3s.
2. Draw scenes with PIL (shapes, arrows, big type), 1080x1920 vertical or 1920x1080.
3. Synth simple music bed with ffmpeg sine/noise or use owned audio; no paid TTS. Chinese narration only if a free local TTS exists on the machine (none on VM 2026-12-21 — captions carry it).
4. Encode H.264 + AAC, verify with ffprobe + frame grab.

Sample: ~/workspace/your_files/explainer-sample.mp4 (why planes fly, 60s vertical).
