# Short-Form Specs

Platform specs, safe zones, duration and hook rules for short-form video (YouTube Shorts first; TikTok/Reels and the domestic packs second). Use alongside `ai_dance_video_production` — that skill owns the dance pipeline; this one owns the frame the platform actually shows.

## The frame the platform shows

Our masters are 720×1280 (9:16). Scale the 1080×1920 reference numbers by 2/3.

| Platform | Safe zone (1080×1920) | Safe zone (720×1280) | Top dead | Bottom dead |
| --- | --- | --- | --- | --- |
| YouTube Shorts | 984×1500 | 656×1000 | 120px / 80px | 300px / 200px |
| TikTok | 900×1492 | 600×995 | 108px / 72px | 320px / 213px |
| Instagram Reels | 996×1400 | 664×933 | 210px / 140px | 310px / 207px |
| Facebook Reels | 1080×1520 | 720×1013 | 100px / 67px | 300px / 200px |

**Universal safe zone: 900×1400 at 1080p = 600×933 at 720p, centered.** Keep every important element — face, heart gesture, end pose, any burned-in text — inside it. The bottom 200px at 720p is covered by platform UI (comments, share buttons, captions): never put the payoff there. The domestic packs (Douyin/Xiaohongshu) follow the TikTok/Reels geometry closely enough to use the universal zone.

## Duration: what the data says

| Duration | Avg completion | Best for |
| --- | --- | --- |
| 0–15 s | ~92% | One fact, one gag |
| 16–30 s | ~84% | One concept, before/after |
| 31–60 s | ~68% | Mini tutorial, story arc |
| 60 s+ | ~48% | Deep explainer only with a strong retention structure |

Shorts are **bimodal**: ~13 s or full 60 s both work; the middle sags. Total watch time is what the algorithm rewards — a 45 s video at 70% completion (31.5 s watched) beats a 15 s video at 40% (6 s). This is why the channel's 60 s line stands: length is not the bottleneck until retention data says otherwise. Never shorten a video to chase completion alone; shorten it only when the retention curve shows a real drop-off.

## Hook and retention checkpoints

- Frame 1 must have visual interest — no blank intro, no logo, no "hey guys". Movement in frame 1; the strongest move/drop lands in the first 3 s (the dance line already cold-opens on the beat).
- 3-second retention is the gate: below 60% gets minimal promotion, 70–85% gets optimal reach, 85%+ is viral territory. Target checkpoints: 70%+ at 3 s, 60%+ at 15 s, 50%+ at 30 s.
- Pacing: a visual change every 1–3 s. Pattern interrupts every 2–4 s hold ~58% average retention vs ~41% for a static shot. No static hold longer than 3 s.
- Captions: 85% of mobile viewers watch muted. Burned-in caption rules live in `caption_craft`; for short-form, max 3–4 words per cue, 20 characters per line at 720p, 42px+ bold sans-serif at 1080p scale.

## Audio and delivery

- Target −14 LUFS integrated, true peak −1 dBTP. Voiceover −12 to −14 dB peak; music −22 to −26 dB under voice (dance Shorts are music-led, so the music IS the primary — the −14 LUFS target is what matters).
- Music starts immediately — no silent intro. Energetic content 120–140 BPM (the dance line runs 148–152; the rule is "beat in the first 3 s", not the exact number).
- Upload: H.264 High Profile, 8–15 Mbps VBR (below 5 Mbps triggers a quality downgrade), .mp4.

## Structure templates (non-dance formats)

- 15 s quick tip: hook 0–1 s → context 1–3 s → content 3–12 s → payoff 12–15 s.
- 30 s explainer: hook 0–1 s → problem 1–5 s → solution 5–22 s → result 22–28 s → CTA 28–30 s.
- 60 s mini tutorial: hook 0–2 s (result first) → setup 2–8 s → steps 8–45 s (~8 s each) → result 45–55 s → CTA + loop 55–60 s (end connects back to the start for replay).

## Sources and credit

- Specs, safe zones, duration/completion figures, hook and retention checkpoints, pacing and audio targets: adapted and reworded from `short-form-video` in github.com/aicodedecode/awesome-muse-skills (`skills-imported/`), which itself adapts calesthio/OpenMontage under **AGPL-3.0** (see its LICENSE-NOTE.md). Internal use only — do not redistribute this file or its content in any published product or public repository without an AGPL-3.0 review.
- Dropped in adaptation: the upstream `subtitle_gen` / `music_gen` / OpenMontage tool references (those tools do not exist here), the unsourced "2025 report" precision (figures are directional, not gospel), and the 1080×1920-only framing (rescaled to the channel's 720×1280).
- Channel-specific rules (60 s line, cold open, beat-mapped editing) come from the user's own standing instructions and `ai_dance_video_production`, which override anything here.
