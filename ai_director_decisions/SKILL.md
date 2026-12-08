# AI Director Decisions

The **judgment layer** our other video skills don't carry: *why* this lens, *why* this camera position, *why* this light, *why* this blocking — decided by rule and lookup, before any prompt is written. The sibling skills own structure and wording; this one owns the decisions they consume.

**Use alongside, not instead of:**
- `film_crew_preproduction` — owns the non-drama pipeline, gates, `visual_cause`, case library. This skill feeds its DP/art stages with decided lens/light/blocking values.
- `short_drama_preproduction` — owns drama locks, ledgers, storyboard IDs, speech-rate, prompt lint. This skill feeds its P3 storyboard with per-shot lens, emotion and spatial decisions.
- `multishot_video_prompting` — owns how a decided shot is *phrased* for a model. Decide here first, phrase there.
- `animated_short_film` — owns animation pipeline discipline; the emotion engine (§4) and lens rules (§1) apply to its shots unchanged.

**Order of work:** decide (§1–§5) → hand the decisions to the owning skill → phrase/compile there. Never write a prompt first and rationalize the "direction" afterwards.

## 1. Lens by observable result (optics)

Video models respond to **observable lens results**, not camera metadata. Never use `85mm` / `f/1.4` / ISO / lens brand names as the control. Control with: field-of-view angle (internal selection), camera-to-subject physical distance, and the visible result written into the prompt.

**FOV anchors** (diagonal): `8° · 18° · 29° · 47° · 84° · 107°` (+ `135°` only when the whole segment is environmental action).

**Content → lens decision table** (select silently before writing):

| Content | Lens |
|---|---|
| Intimate face, environment still visible | 84° intimate wide |
| Mid-shot portrait | 29° short portrait |
| Tight emotional close-up | 18° classic tele |
| Distant hidden observation | 8° ultra-tele + foreground occlusion |
| Natural documentary action | 47° standard |
| Wide environmental action | 84° classic wide |
| Large-scale geography | 107° rectilinear wide |

Rules:
- **Lock a lens family at project start**: 2–3 lens personalities for the whole piece (e.g. "environment 84°, dialogue 29°, observation 8°"). Per-shot choices must fall *inside* the locked family; never introduce a new lens character mid-piece.
- **Drift diagnosis**: if a shot keeps rendering the wrong "wide/tele feel", first check whether one beat mixes incompatible content classes (e.g. intimate face + large geography in the same beat) — that is the #1 cause of lens drift, ahead of wording.
- Multi-shot sequences carry an explicit **lens-consistency statement**: same lens personality restated per shot, so the model doesn't re-roll the optics at every cut.

## 2. Camera & light by reverse lookup (A→B→C→D)

Don't reason each shot's camera/light from zero, and don't ask the user a long questionnaire. Narrow in four steps, in order, never skipping a level:

- **A — Genre/type** → whole-piece baseline (camera class + lens character + main focal range + lighting system + ratio). Once per project.
- **B — Scene type** → this scene's camera and light. Once per scene.
- **C — Character function** → how *this* character is photographed (function in the story, not appearance). Once per character. **Never skip C and go straight to choosing a camera position.**
- **D — Plot node** → how the light *changes* for this specific shot (scheme / color temperature / ratio shift). Once per shot.

Each lookup returns a **primary + a variant**, each with its one-line rationale (why this pairing serves this content — e.g. noir: "darkness itself is information; occlusion and a 6:1+ ratio turn 'can't see' into a narrative device"). If still undecided after D, ship A's primary + the closest B/C row — do not stall waiting for an answer. If the user must choose, offer two candidates, each with its reason and its visible result; never answer "either works".

## 3. Blocking as coordinate data (cross-shot spatial lock)

For any scene with 2+ characters or significant props, prose descriptions per shot are forbidden — they drift. Instead:

1. **Build the scene's blocking baseline first**: every present character's coordinates, facing, posture, held items; prop positions; the camera-position reference. This baseline is a locked asset.
2. **Each shot takes its numbers from the baseline** and changes *only* fields that genuinely change in that shot. Unchanged characters are inherited and frozen (`locked`).
3. **No coordinate changes without evidence**: no character's position, facing or posture may change unless the shot explicitly states **who moves, from where to where, and over how long**.
4. Design the *reason* for a move first (which narrative beat it serves), then lock it into coordinates — never use camera movement to compensate for unmotivated blocking; the shot won't get better.
5. Spatial data stays out of the prompt body as raw parameters: the prompt receives the *translated visible result* of the baseline, per shot.

## 4. Single-shot emotion engine (performance, not facial expressions)

Emotion is not "what the face looks like" — it is a process: the character receives information, protects themselves, and makes a choice. For any shot carrying a real emotional turn, write the **emotion proposition** first:

```text
desire (what they want) + cost (what they fear losing)
+ social mask (what they must appear to be)
+ trigger (which stimulus changes their understanding)
+ involuntary leak (what the body betrays first)
+ strategy (how they regain control)
+ decision (what they finally do)
+ residue (what remains after control returns)
```

Then stage it with the **8-beat algorithm** (select the beats the scene needs; not all must appear):

1. Baseline/mask → 2. Stimulus → 3. Cognitive delay (old expression lingers; gaze stalls or defocuses) → 4. Body reacts first (breath, swallow, fingers, weight shift — before any full expression) → 5. Control (re-composes: breath, eye contact, straightens an object) → 6. Micro-leak (one-sided mouth corner, lower eyelid, voice tail, habitual hand movement) → 7. Choice/action (a line, putting something down, leaving) → 8. Residue (expression does *not* return to neutral).

Naturalness rules:
- **Delay**: information arrives, understanding follows, emotion forms last. Never put the trigger and the final expression in the same instant.
- **Misalignment**: channels don't sync — the mouth keeps the polite smile while the eyes darken first; the voice thins while the posture holds.
- Write **behavior, not feelings**: "gaze stops on the other person's shoulder and no longer meets their eyes" beats "she is sad". If a line in a performance description names an emotion with no visible behavior attached, rewrite it.

## 5. Director presets are mechanisms, not adjectives

Picking a director reference is a decision, made the same way as §2: by mechanism, with counter-examples.

- A preset is only usable if stated as **mechanisms with numbers** — e.g. Hitchcock = "give the secret to the audience first; sustain 20–60 s between the audience learning the danger and it reaching the character; the camera is an embodied voyeur — look / seen / reaction triples make up half the shots; threat lives in bright, tidy, in-use spaces, shadows stay readable geometry, ratio stays a hard 4:1".
- Every preset choice must name **what it is not**: the nearest-neighbor confusion and the mechanism difference (Fincher's system-view surveillance ≠ Hitchcock's embodied voyeur), and **when to switch away** (audience must stay as ignorant as the character → not Hitchcock).
- Ban standalone style adjectives ("王家卫式忧郁", "诺兰式宏大") from decision documents. If a preset can't be restated as mechanisms + a counter-example, it isn't chosen yet.
- One preset per piece, locked at the start alongside the lens family (§1) — presets chosen per-shot produce pastiche, not direction.

## 6. Pre-storyboard judgments (run before any shot list)

For each scene, take three judgments first; the shot list is then checked against them:

1. **Fulcrum**: which beat is the scene's pivot, and how is it treated (held, accelerated, withheld)?
2. **Relationship geometry**: for dialogue/multi-character scenes, fix the relationship line — who sits/stands on which side, the triangle of camera positions it permits, and the compensation if the axis must be crossed.
3. **Blocking motive**: every move in the scene must name the narrative beat it serves.

After the shot list exists, audit it against the scene's beats: **a beat with no shot gets a shot added; a shot serving no beat gets cut.** Finding this at storyboard stage costs 1; finding it at generation costs 100.

## Not adopted from the source

- Its full P0–P6 pipeline, asset system, stage gates and platform (OmniAiLab) parameter layer — our pipeline ownership already lives in the sibling skills above; duplicating it would fork the discipline.
- The 20 director presets, 7 aesthetics recipes, camera/lighting preset indexes and 6 case studies as files — the *method* (§2, §5) is what's portable; pull a specific preset's full text from the source repo when a project actually selects that director.
- Its motion-design / code-render promo channels and Remotion reference implementations — a different production line (UI motion), out of scope for the director-judgment layer.

## Sources and credit

- FOV-anchor optics and the content→lens decision table, the A→B→C→D reverse-lookup dispatch with per-row rationale, the blocking-baseline coordinate protocol, the single-shot emotion engine (proposition + 8 beats), mechanism-grade director presets, and the pre-storyboard judgment trio: distilled from `omniailab-ai-director` by OmniAiLab / tomatoparkdao (github.com/tomatoparkdao/omniailab-ai-director, **MIT License**; verified first-hand 2026-12-05: 85 stars, last push 2026-10-16; SKILL.md + references/OPTICS, CAMERA-LIGHT, BLOCKING, shot-emotion-engine and examples/camera-light/调度反查表 read in full or in part).
- Distillation, compression and routing to sibling skills are this workspace's own; no source text is reproduced beyond short quoted fragments inside the rules above.
