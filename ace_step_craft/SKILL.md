# ACE-Step Craft

Companion to `ace_step_song_production`. That skill owns the user's production pipeline and delivery gates (locked voice, per-section lyric verification, climax evidence). This skill owns the *craft knowledge* underneath it: how to write captions and lyrics the model responds to, which model/task mode fits a job, and how to iterate and repair instead of regenerating blindly.

## Local setup facts (do not override)

- The user runs ACE-Step 1.5 LOCALLY at `~/workspace/acestep-test/` — free-only, no hosted music APIs (RunComfy, Scenario, RunPod, ElevenLabs, Suno are all out of bounds).
- Proven local recipe: `acestep-v15-turbo`, DiT-only (LM off), int8_weight_only, forced-bf16, 8 steps, shift=3.0, split lyric loads with 2 s crossfades and level-matching. The locked vocal-identity caption wording stays byte-identical across songs — it occupies the "vocal character" dimension of every caption and is never edited by this skill's advice.
- Model-zoo facts below come from the official docs as of the source skill's verification (2026-07-10). ACE-Step docs evolve quickly: before relying on a new task mode or parameter, re-check the installed build's docs in the repo.

## Caption craft

The caption is the most important input. Write it across up to nine dimensions, combining several per caption:

| Dimension | Examples |
| --- | --- |
| Genre | big-room EDM, melodic techno, gospel house, drum & bass |
| Emotion | euphoric, melancholic, defiant, tender |
| Instruments | live fiddle, upright piano, 808 drums, brass section |
| Timbre texture | warm, crisp, airy, punchy, lush, raw |
| Era | 80s synth-pop, 2010s EDM, vintage soul |
| Production style | live recording, studio-polished, lo-fi |
| Vocal character | **LOCKED for this user — never rewrite** |
| Rhythm feel | driving, groovy, laid-back (never a BPM number) |
| Structure hints | building intro, dramatic bridge, explosive final chorus |

Rules:

- Specific beats vague; combine dimensions to anchor direction.
- Never put BPM, key, or tempo numbers in the caption — those are dedicated parameters.
- Conflicting descriptors degrade output. Fix by repetition reinforcement (repeat what matters most) or by turning the conflict into evolution ("starts soft strings, ends full band").
- Granularity is a control dial: fewer details = more model freedom, more details = more control. Spend detail on what the song cannot afford to get wrong.
- Caption ↔ lyrics consistency check before generating: instruments named in the caption match instrumental tags in the lyrics; caption emotion matches energy tags; vocal description matches vocal-control tags. The model does not resolve conflicts for you.

## Lyrics as a temporal script

- Structure tags: `[Intro] [Verse] [Pre-Chorus] [Chorus] [Bridge] [Outro]`, dynamic `[Build] [Drop] [Breakdown]`, instrumental `[Instrumental] [Guitar Solo] [Piano Interlude]`, special `[Fade Out] [Silence]`.
- Combining tags: one modifier is fine (`[Chorus - anthemic]`); five-modifier stacks are not. Complex style belongs in the caption, not the tags.
- Vocal-control tags: `[powerful belting]`, `[falsetto]`, `[whispered]`, `[raspy vocal]`, `[harmonies]`, `[call and response]`, `[ad-lib]`, `[spoken word]`. Energy tags: `[building energy]`, `[explosive]`, `[high energy]`, `[low energy]`, `[euphoric]`, `[melancholic]`, `[dreamy]`.
- Singability: 6–10 syllables per line, counts consistent within a position (±1–2). UPPERCASE raises intensity; parentheses become backing vocals; vowel extension works but is unstable — use sparingly.
- Anti-"AI-flavored" diagnostics (reinforces the user's lyrics gate #1): adjective stacking, rhyme chaos, mixed metaphors, lines too long to sing in one breath, content bleeding across structure tags. One core metaphor per song, explored from several sides.
- Duration math: intro/outro ≈5–10 s each, instrumental sections ≈5–15 s; 2V+2C ≈120–150 s minimum, +bridge ≈180–240 s, full song ≈210–270 s. Slower BPM needs more duration for the same words. When in doubt, estimate longer — a rushed song is worse than a long one.
- Language: always set the language parameter explicitly for non-English lyrics. Cantonese is `yue`, NOT `zh`. Write lyrics in the target language's script, never transliteration.

## Model zoo and task modes

- `acestep-v15-turbo` — 8-step SFT, the fast default for text-to-music/vocal ideation (and the user's proven local build).
- `acestep-v15-base` — 50-step, CFG-enabled; required for extract / LEGO / complete and for fine-tuning workflows.
- `acestep-v15-sft` — 50-step, SFT quality when turbo's speed is not the constraint.
- XL (4B DiT) — higher quality, much more VRAM (≥12 GB with offload/quantization, ≥20 GB without).
- LM sizes 0.6B / 1.7B / 4B — larger LMs compose and copy melody better. The user's pipeline runs DiT-only; treat LM modes as unexplored until tested locally.

Task modes beyond text-to-song (verify against the installed build before first use):

- **Repaint** — regenerate one time span of an existing track (`repainting_start/end` + a concise instruction); audition both boundaries. This is the local repair tool for one weak section — prefer it over full regeneration when available.
- **Extract** — isolate a named stem from a mix (base-capable model).
- **LEGO** — build layer by layer so later parts hear earlier tracks (drums → bass → harmony → lead).
- **Complete** — add specified instruments to an incomplete track (source audio + instruction + style caption).
- **Cover** — style transfer from source audio; `audio_cover_strength` lower = more transfer. Rights rules below apply in full.

## Iteration and repair

Four rounds, in order:

1. Broad caption, batch of 4–8, random seeds.
2. Keep the best direction; prune contradictory caption terms; lock duration/BPM if needed.
3. Fix the seed only when a candidate is close and you are testing one or two changes.
4. Repair locally (repaint a span, trim, assemble in post) instead of regenerating the whole song.

Failure → repair table:

| Failure | Repair |
| --- | --- |
| Muddy mix | Simplify instrumentation, sparser arrangement, more space |
| Weak chorus | Shorter chorus text, `[Chorus - powerful]`, one memorable instrument |
| Lyric slurring | Fewer syllables per line, clearer structure tags, new seed |
| Generic output | Add production context, one distinctive rhythmic/harmonic cue |
| Prompt conflict | Remove competing genres / impossible stacks |
| Duration drift, repetition | Generate shorter, trim, assemble in post |

## Custody and rights

- Save full metadata with every kept artifact: model, LM, task type, caption, lyrics, duration, BPM/key/time signature if set, seed(s), steps, guidance/shift, reference-audio provenance, output format, verification date.
- "Make it like [artist/song]" is always rewritten into abstract attributes (era, instrumentation, tempo range, mix density, vocal energy, harmony language, production texture, mood, structure) — never a real singer's voice clone, never a recognizable melody recreation. Published songs are originals only.
- ACE-Step model repo and weights are MIT; **ACE-Step DAW is AGPL-3.0** — do not bundle or host the DAW under MIT assumptions.

## Sources and credit

- Caption/lyric craft, tag taxonomy, duration math, language codes: adapted from `acestep-songwriting` in the official ACE-Step 1.5 repo (github.com/ace-step/ACE-Step-1.5, MIT).
- Model zoo, task modes, iteration strategy, failure-repair table, custody/QA: adapted from `ace-step` by calesthio (github.com/calesthio/generative-media-skills, MIT).
- Both were rewritten for this user's local, free-only, locked-voice pipeline; all hosted-API material was dropped.
