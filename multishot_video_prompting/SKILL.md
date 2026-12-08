# Multi-Shot Video Prompting

Prompt structure for multi-shot video generation: one prompt, several shots, one locked character. Use when a video brief needs more than one shot in a single generation — dance segments with a camera change, story beats, trailers, concert interludes. Works with any shot-based video model; the wording below is model-agnostic.

## When to use

- A segment needs a camera move or a cut inside one generation (not just a static shot).
- Character identity must survive across shots in the same clip.
- A scene has quoted dialogue that should lip-sync.
- A trailer/teaser needs a multi-beat arc in 5–12 s.

Do not use it to replace the dance pipeline's per-segment prompts (`ai_dance_video_production` owns those). Use it to make each segment's prompt stronger, and for multi-shot one-offs.

## The 8-component prompt structure

Include what matters, omit what doesn't:

1. **Shot / framing** — wide establishing, medium, close-up, Dutch angle.
2. **Camera movement** — static, slow push-in, aerial, handheld, arc, dolly zoom.
3. **Subject description** — the physical detail that must persist across shots (the identity anchor).
4. **Action beats** — one beat per sentence; mark shots explicitly (`Shot 1 / Shot 2`).
5. **Setting / environment** — location, era, weather, time of day.
6. **Lighting / palette** — one lighting idea; pick and commit.
7. **Style / grade / era** — e.g. "anamorphic lens, teal-orange grade, 35mm film grain".
8. **Audio** — ambient, diegetic, music direction (textural only); quoted dialogue for lip-sync.

Prompt length: 200–400 words for hero shots, 80–150 for inserts. Long structured prompts are rewarded by shot-based models; terse prompts are not.

## The identity rule (the one that matters most)

**Repeat the identity verbatim in every shot block.** "The same character", pronouns, or "her again" do not work — the model treats each shot as if described cold. Repeat the 3–6 disambiguating visual attributes word-for-word in every shot: face, hair, outfit, proportions, colors.

For Nana, that means the locked description (long wavy chestnut-brown hair, the episode's outfit in full, black ankle boots) appears identically in Shot 1, Shot 2, Shot 3 — never paraphrased, never shortened. This is the same discipline as the character lock in `image_prompt_craft`, applied per shot.

## Multi-shot pattern

```
Shot 1 (wide aerial establishing, slow push-in):
<setting, first light, atmosphere>

Shot 2 (medium, low angle, handheld):
<subject — FULL identity verbatim> — <action beat>.
<reaction / detail>

Shot 3 (extreme close-up, rack focus):
<focus pull from A to B>.
<subject> says: "<line>"

Style: <lens, grade, grain>
Audio: <soundscape, music direction>
```

## Subject transition primitives

Name the transition explicitly — it helps the model build the cut:

- **Revealing** — subject becomes visible mid-shot (camera move or subject move): "the camera trucks right to reveal <subject> pressed flat against the wall."
- **Disappearing** — subject leaves frame by motion or occlusion: "sprints into the doorway and is swallowed by shadow; camera holds on the empty threshold."
- **Switching** — focus or framing transfers subject to subject (rack focus / camera move).
- **Alternating focus** — focus oscillates between two subjects within one shot.

## Lip-sync pattern

```
<Name> says: "<line>."
<Name>, half a step behind, replies: "<line>."
```

- Use `says:` / `replies:` exactly; mouth shapes key off the quoted strings.
- Keep lines short (≤ ~6 words on fast-cut shots) or lip-sync drifts.
- Single-speaker monologue: keep the camera close and static on the speaker.

## What to avoid

| Don't | Why |
| --- | --- |
| 4+ simultaneous actions in one shot | Motion coherence collapses — split to multi-shot |
| Readable text / logos inside the clip | Text rendering is unreliable — handle text in the edit, never in the prompt |
| Conflicting lighting ("bright noon" + "neon night") | The model picks one and ignores the other |
| Long dialogue on fast-cut shots | Lip-sync drifts |
| A full multi-instrument score described in the prompt | Keep audio direction textural; real scoring is the music pipeline's job |
| Identity described once and then referenced by pronoun | Each shot re-derives identity — repeat it verbatim |

## Iteration strategy

1. Block out shape — one shot, short duration. Confirm composition.
2. Lock the seed once a composition reads; iterate variants on the same seed.
3. Upgrade detail — same seed, tighten camera + lighting language.
4. Extend or multi-shot — only after the single-shot version is clean.
5. Promote to final — record prompt, seed, duration in the episode's production log so retakes stay consistent.

## Field rules from built-in-video practice (muse-video-prompt-skill)

Adapted from masonmosen/muse-video-prompt-skill (MIT, © 2026 Mason Mosen) — a hands-on closed loop for Muse's built-in video. Only the parts not already covered above or by the dance/drama pipelines:

- **Reference-image practicalities**: upload reference files with ASCII filenames only — non-ASCII (Chinese) filenames are rejected upstream with a 400; rename first. State the reference's scope in the prompt ("reference controls face only — not outfit, accessories, hair, or background") so the model doesn't copy undeclared parts. Reuse the character description **verbatim** in every segment prompt; paraphrasing it is the #1 cause of face drift.
- **Strong constraints for absence**: anything that must NOT appear (a person who must stay out of frame in POV shots, a prop, a camera) needs a standalone, strongly-worded constraint paragraph. A weak inline mention gets ignored and the forbidden element walks in.
- **Segment chaining**: for >10 s pieces, open each segment prompt by declaring its place ("segment N of a 30 s piece, seconds X–Y, continuing the same character/scene/light/texture as the previous segment, outfit and face strictly unchanged"), write only that segment's 2–3 shots, and chain generation from the previous segment's snapshot instead of re-uploading references.
- **Blind-spot disclosure on delivery**: frame extraction verifies composition and identity, not audio, lip-sync, or motion continuity. Every delivery lists those as explicit user-final-check items — never present a frame-checked clip as fully verified.
- **Case cards**: after each notable experiment (success or failure), file a one-card record — prompt essentials / result / what drifted / lesson — in the project's working folder. Failed cases stay in the library; they mark the model's real limits.
- **The global prompt block (six-part template)**: for a multi-segment piece, write ONE master prompt whose fixed fields are pasted unchanged into every segment prompt; only the beat field changes per segment. Field order: (1) duration + aspect ratio + one-line scene summary; (2) character — age, build, face, hair, costume, itemised exactly as in the identity rule above; (3) scene — location, time, light, atmosphere; (4) beats — this segment only (see timeline discipline); (5) camera language — position, movement, shot size, stabilised or handheld, AND the camera moves that are forbidden; (6) sound — ambience, foley, dialogue. Then two closing fields: the reference-scope statement (above) and a restriction list — every forbidden item as its own line (deformity, morphing, skin-smoothing, named content). The restriction list only grows: anything that failed once is added permanently.
- **Timeline discipline**: beats inside a segment prompt carry second marks (0–2 s / 2–5 s / 5–10 s), but the timeline is written per ≤10 s segment, never as one 15/30 s arc inside a single prompt — given an over-long timeline the model compresses it and the beats smear. A long piece is a chain of short timelines, not one long one.
- **Stitch and join QC**: before concatenating, ffprobe every segment and confirm identical width/height/codec — a mismatched segment is normalised first, never concatenated raw; same-spec segments join losslessly (`ffmpeg -f concat -c copy`). Frame-check the assembled piece at every segment join (±1 s either side) plus at each key beat, not just mid-segment: joins are where face swaps, costume jumps, and scene breaks actually show.

## Sources and credit

- Field rules section (reference-image practicalities, absence constraints, segment chaining, blind-spot disclosure, case cards, six-part global prompt block, timeline discipline, stitch/join QC): adapted and reworded from masonmosen/muse-video-prompt-skill (github.com/masonmosen/muse-video-prompt-skill), **MIT**, © 2026 Mason Mosen. Its own template fields were in turn reworked from LuoJiangYong/muse-video-skill (MIT), per the source's notes.
- 8-component structure, multi-shot pattern, verbatim-identity rule, transition primitives, lip-sync pattern, iteration strategy: adapted and reworded from `seedance-video-prompting` in github.com/aicodedecode/awesome-muse-skills (`skills-imported/`), which itself adapts calesthio/OpenMontage under **AGPL-3.0** (see its LICENSE-NOTE.md). Internal use only — do not redistribute this file or its content in any published product or public repository without an AGPL-3.0 review.
- Dropped in adaptation: the upstream paid-gateway integration (fal.ai keys, per-clip costs, `video_selector` routing — the user runs free-only), the Seedance Elo/model-version claims, and the "preferred premium default" framing. The prompt craft is model-agnostic and applies to any shot-based generator.
- Character-lock wording for Nana comes from the user's own standing rules and `image_prompt_craft`, which override anything here.
