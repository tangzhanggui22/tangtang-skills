# Video-Use EDL (transcript-first editing, local adaptation)

Edit raw footage by reading it, not watching it: transcribe with word timestamps, pack takes into one markdown file, reason over text, emit an Edit Decision List (EDL), render with ffmpeg, self-evaluate at cut boundaries. Use for talking-head/long narrated footage cleanup (filler/dead-space removal), multi-take assembly. Not for generated-shot pipelines （糖糖和团团/Nana are shot-based, not take-based).

Pattern adapted 2026-12-10 from browser-use/video-use (MIT). Upstream requires a paid ElevenLabs Scribe API key — **not used here**; transcription is local faster-whisper (`~/workspace/tools/faster-whisper/`, word_timestamps=True when cutting at word boundaries). No code copied; helpers are reimplemented on our stack (ffmpeg_skill for typed cuts).

## Pipeline

1. **Ingest:** ffprobe every source (duration/fps/resolution/audio). Inventory before proposing anything.
2. **Transcribe:** faster-whisper per source, word-level timestamps. Cache transcripts next to sources; never re-transcribe unchanged files.
3. **Pack:** one `takes_packed.md` — every take as timestamped phrases, compact enough to read whole (~12KB beats 30k frames).
4. **Reason → EDL:** cuts only at word boundaries; drop fillers/false starts/dead air; write `edl.json` (source, in, out, reason per segment) + `project.md`. Show the plan before rendering long jobs.
5. **Render:** per-segment extract → lossless concat where possible (ffmpeg_skill cut/join); 30ms audio fades at every cut boundary (no pops); subtitles burned LAST in the filter chain (overlays must never cover captions — caption_craft rules apply).
6. **Self-eval:** probe output, extract frames at each cut boundary ±0.5s, check for flash frames/audio pops; loop max 3 fixes, then report honestly.
7. All outputs in `<videos_dir>/edit/`; sources untouched.

## Hard rules

- Never dump raw frames into context as the primary surface; transcript first, frames on demand.
- Cut points from measured word timestamps, never estimated from script timing.
- No paid transcription/TTS APIs; local faster-whisper only.
