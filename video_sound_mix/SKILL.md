# Video Sound Mix

Mix targets for video audio: loudness, ducking, SFX placement, and AI-voice processing — all with free local tools (ffmpeg). Use for the tech tutorial channel's narration mixes and for finishing concert/short audio. The song pipeline (`ace_step_song_production`) owns song mastering; this skill owns the mix where voice meets music and effects.

## Quick reference

```
DIALOGUE:       -12 dB peak  |  -16 to -14 LUFS integrated
MUSIC BED:      -30 to -20 dB (18–20 dB below dialogue)
SFX:            -18 to -12 dB (6 dB below dialogue minimum)
TRUE PEAK:      never exceed -1.5 dBTP
TARGET LUFS:    -14 LUFS (YouTube / Shorts / TikTok / Reels) | -16 LUFS (podcasts)
WHOOSH TIMING:  start 10–20 ms BEFORE the visual, duration 400–500 ms
VOICE EQ:       high-pass 80 Hz, cut ~500 Hz, boost 2–5 kHz, cut 6–8 kHz
VOICE COMP:     3:1 ratio, 1–5 ms attack, 10–20 ms release
```

## Platform loudness targets

| Platform | Integrated LUFS | True peak |
| --- | --- | --- |
| YouTube / Shorts | −14 | −1.5 dBTP |
| TikTok / Reels | −14 | −1 dBTP (prioritize 2–4 kHz for phone speakers) |
| Spotify | −14 | −2 dBTP |
| Apple Podcasts | −16 | −1 dBTP |

YouTube normalizes down, not up — a quiet mix stays quiet. Deliver at target, don't rely on the platform to fix it. Technical floor: 48 kHz, 24-bit preferred, 192 kbps minimum, noise floor below −60 dB, at least −6 dB headroom in the final mix.

## Ducking (voice over music)

- Music must sit **20 dB below** foreground speech (accessibility baseline).
- Duck music **6–12 dB** when narration is active; for dense educational content, up to **22 dB**.
- Lower the music a further 4 dB from where it sounds right — mixes always feel louder to the mixer than to the viewer.
- EQ trick: cut **2–4 kHz** on the background music to clear the intelligibility band for voice.
- Adjust in **1 dB increments** from a −20 dB baseline upward; never guess in big jumps.
- Sidechain the music to the voice track for automatic ducking where the edit supports it.

## Music selection by content type

| Content | BPM | Mood |
| --- | --- | --- |
| Calm explainer / tutorial | 60–80 | Contemplative, focused |
| Corporate / testimonial | 60–100 | Professional, credible |
| Standard explainer | 90–110 | Steady, not distracting |
| Upbeat explainer / promo | 110–130 | Enthusiastic, approachable |
| High-energy / product demo | 120–140 | Exciting, urgent |
| Action / fast-paced | 140–200 | Adrenaline |

Always instrumental under voiceover — lyrics compete with narration. Choose dynamically even tracks; avoid dramatic crescendos or beat drops under speech (the dance line's drops belong to dance videos, not under narration).

## SFX placement

| SFX | Use | Duration | Level |
| --- | --- | --- | --- |
| Whoosh / swish | Transitions, slide changes | 400–500 ms | −18 to −12 dB |
| Pop / pluck | Text appearing, bullet points | <200 ms | −15 to −12 dB |
| Click / tap | UI interactions | <100 ms | −20 to −15 dB |
| Riser / swell | Building to a reveal | 1–3 s | −18 to −12 dB |
| Impact / hit | Key reveal, important stat | <300 ms | −12 to −6 dB |

- Start a whoosh 10–20 ms before the visual transition (the brain processes audio faster); the whoosh's energy peak must coincide with the moment of greatest visual change.
- Fine-tune sync in 1-frame increments. When stacking whooshes, keep them in different frequency bands.

## AI-voice processing chain (narration)

Applies to any synthetic narration voice (the tutorial channel's voice, or any AI voiceover). AI voices have inconsistent dynamics — compression matters more than for human speech.

1. **High-pass filter:** 80–100 Hz — removes rumble and low-frequency TTS artifacts.
2. **EQ:** cut ~500 Hz (muddiness); boost 2–5 kHz +2–3 dB (presence); gentle cut 6–8 kHz (sibilance); optional boost 120–250 Hz for thin voices.
3. **Compression:** ratio 3:1 (range 2:1–4:1), attack 1–5 ms, release 10–20 ms (30 ms if pumping), threshold −26 dB (target −4 to −6 dB gain reduction), output gain +6 dB.
4. **De-esser:** target 6–8 kHz if sibilance remains.
5. **Limiter:** ceiling at −1.5 dBTP.
6. Always test the final mix on phone speakers — if the voice disappears, boost 2–4 kHz more aggressively.

## Mix checklist

- [ ] Integrated loudness at target (−14 LUFS video / −16 LUFS podcast)
- [ ] True peak below −1.5 dBTP, no clipping
- [ ] Music ducked 18–20 dB under narration
- [ ] SFX lead their visuals by 10–20 ms
- [ ] Voice intelligible on phone speakers
- [ ] No dead air under narration in tutorial cuts (dead air = scroll-away in Shorts)

## Sources and credit

- Level targets, ducking rules, BPM table, SFX placement and timing, platform LUFS targets, AI-voice processing chain: adapted and reworded from `video-sound-design` in github.com/aicodedecode/awesome-muse-skills (`skills-imported/`), which itself adapts calesthio/OpenMontage under **AGPL-3.0** (see its LICENSE-NOTE.md). Internal use only — do not redistribute this file or its content in any published product or public repository without an AGPL-3.0 review.
- Dropped in adaptation: the upstream `audio_mixer` tool references (that tool does not exist here — mixes are ffmpeg), the ElevenLabs-specific guidance (the chain above is tool-agnostic and applies to any synthetic narration voice), and the genre-recommendation filler. The numbers are the value.
