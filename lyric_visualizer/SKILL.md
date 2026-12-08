# Lyric Visualizer

Beat-synced motion-graphics videos drawn from a song — no video-generation budget spent. A song's visuals are built as code (HTML/Canvas/SVG animation, screen-recorded, or ffmpeg-drawn frames) timed to the song's own beat map. Use for ACE-Step songs that don't yet have a concert video: a lyric video, a visualizer, or a kinetic-type piece that can ship while video budget is spent on Shorts.

## Why this exists

Concert videos cost video-generation budget; songs do not. A code-drawn visualizer turns any finished song into a watchable video with zero generation spend — lyrics on screen, motion that lands on the beat, a style bible per song. It is a complement to the concert line, never a replacement: when a song gets a concert, the concert is the video; until then, the visualizer is.

## Production path (Linux VM, free tools only)

No macOS/Swift renderer is available here, so the draw layer is:

- **HTML/Canvas/SVG single file** (9:16 for Shorts, 16:9 for longs), animated with requestAnimationFrame against the song's timecode; screen-record the playback, or
- **ffmpeg drawtext / gradients / zoompan** for simpler kinetic-type pieces.

Either way: vector shapes, self-drawing line art, kinetic type, particles, glow. No image/video generation services, no paid APIs, no keys. Draw characters procedurally or use supplied character art; never prompt a generator for the visuals.

## 1. Intake and music map

Start from the finished song master (ACE-Step output) and a creative brief (one sentence of direction + the song's theme). Optional: lyrics file, aspect ratio, audience.

- Listen to the whole song. Mark opening, verses, hook, drop, peaks, breaks, ending against a **drift-following beat map** — key every cue to the map, never to a computed BPM grid: generated songs drift, and a grid-derived cue lands late by the final chorus.
- Record song times, bars and key moments in a TIMING note. Pick excerpts only at musical boundaries.
- Research the song's subject for specific, surprising details (real facts, visual metaphors, jokes that can become on-screen lines). Save source links and dates; distinguish invented jokes from facts.

## 2. Plan, then build

Write a short PLAN before building: style bible (palette hex values, line weights, glow, type, texture), a bar-keyed storyboard for every section, the recurring motif and its payoff, the opening hook, the core peak, calm beats, and deliverables.

- **Default direction:** purposeful, surprising animation — varied scale, rhythmic camera changes, callbacks that keep the viewer hooked, every hit landing on the music. Preserve a readable focal subject; use brief pauses to make peaks land.
- **Motif + payoff:** one visual motif recurs through the song and pays off at the climax (the same discipline as a song's lyric image — one concrete image carried through).
- **Quiet beats matter:** calm sections get stillness, not filler motion. A held frame before a drop makes the drop land.

## 3. Build, preview, final

- **Preview first, final last.** Render only the affected time range as a draft; inspect stills and the opening/peak/ending with sound. Check beats, type readability, frame bounds, section joins, the motif, and unintended blank frames.
- Render the final only when the preview reads clean. Never render over a delivered final — new name each time.
- Finish: place sound effects and visual cues on the scene's own events (whoosh, riser, impact, shimmer — synthesized, free, deterministic). Keep effects subordinate to the music; never bloom on a flash frame.
- Review the opening, the peak and the ending with sound; log versions, render times and known issues in the song's production notes.

## 4. Lyric discipline

- Lyrics on screen follow `caption_craft` (scarce emphasis over a verbatim rail, timing, luminance-aware readability). Never show a full verse as a wall of text; one phrase at a time, timed to the vocal.
- No readable text other than the lyrics and the song title — no fake logos, no brand marks, no invented credits.

## Sources and credit

- Beat-map discipline (drift-following map, never a BPM grid), bar-keyed storyboard, style bible, motif + payoff, preview-then-final workflow, finish cues on musical events: adapted and reworded from `motion-graphics-music-video-noimage` in github.com/aicodedecode/awesome-muse-skills (`skills-imported/`), whose front matter declares **MIT**. Internal use; the original is a Claude Code skill built on a macOS Swift/Ruby renderer — that renderer is not available here and is not used; the adapted path above uses HTML/Canvas and ffmpeg on Linux instead.
- Dropped in adaptation: the Swift/Ruby execution layer (`mv.rb`, Rake tasks, Metal shaders, SoundSynth), the Fal paid-audio options, and the macOS-only requirements. The method is the value; the tooling is replaced.
- Lyric rules come from the user's own `caption_craft` and `ace_step_song_production`, which override anything here.
