# Short Drama Pre-production

Script → asset locks → shot breakdown → prompt drafts → text-level QC for short drama and comic drama （短剧/漫剧）. **Model-agnostic**: the target video model is a project parameter (default: the user's built-in video pipeline); prompt format follows the target model. This skill produces pre-production documents only — no media generation, no uploads.

Structure adapted from ZenStory's drama-skills (MIT); lock-ledger, dialogue, and gate discipline adapted from 漫剧老李 (MIT). Both sources were Seedance-oriented or project-specific; everything below is rewritten model-agnostically for this workspace.

## Stage order (never skip or invert)

P0 立项锁 → P1 剧本门控 → P2 资产包 → P3 调度+分镜 → P4 提示词 → P5 质检

## P0 — Opening locks: ask, never assume

Before any writing, put the locks to the user as explicit choices. Any lock left unspecified = stop and ask with options; never silently default, never infer on the user's behalf:

1. **素材来源** — original / adaptation / benchmark-study / topical.
2. **目标模型 + 参数表** — target model, its single-segment duration cap, prompt length budget, reference-image cap. (Model A's grammar never leaks into Model B's prompts.)
3. **画幅** — 16:9 / 9:16 / 21:9, stated identically in the parameter field, the document header, and every prompt.
4. **交付形态** — board / markdown / both.
5. **段缝衔接方式** — for multi-segment work, chosen per project (see Seams).
6. **画风锁** — style card chosen from candidates (or "go with the recommendation"), then frozen; plus an action-intensity tier: R1 restrained-realistic / R2 commercial high-energy / R3 fantastical big-moves.

## P2 — Asset ledger (asset-first: lock before shooting)

Extract every entity from the locked script and code it: **CHR** characters / **AUD** voices / **PRP** props / **SCN** scenes (Uxx for crowd extras). Build an entry only for entities appearing in ≥2 shots or reused later. The asset list is confirmed with the user ("nothing missing, nothing misplaced") before anything downstream starts; batches are confirmed and locked one at a time.

Every entry separates **fixed attributes** from **per-episode state** (with the scenes where the state starts and ends). Core fields:

- **CHR** — facial features itemized (10 points), age band as a number range (never "youthful"), build with height/proportion numbers, identity-appearance trio (occupation markers / costume form+material / bearing), an anti-drift list ("never draw as…"), costume materials itemized. Numbers are copied from the upstream character card only — the asset layer never invents new numbers; if the card changes, downstream entries are marked STALE and re-derived.
- **AUD** — every character with spoken lines （对白/[VO]/[OS]) gets a non-empty voice entry: full description (2–4 sentences: range, texture, delivery habits) + a ≤8-word quick tag. Voice follows the person, not the outfit — a costume change never re-voices a character.
- **PRP** — single-instance lock: one prop exists exactly once in the whole piece. Key props get a four-view spec (front / 45° / top / detail), no hands in frame.
- **SCN** — record spatial facts before any image: a coordinate system (orientation basis, fixed objects, entrances, no-go zones) that never changes wording across episodes; a master empty-plate description (the scene's source of truth); an era anchor ERA (year / region / tech level / forbidden elements / must-appear elements).
- **State variants carry effective ranges**: SET_STATE (scene damaged / power out / weather / festival, from EPx-shot y to EPz — no end written = continues by default) and CHAR_STATE (helmet off / soaked / injured — always state where the removed item went and the physical consequence on the body, e.g. flattened hair). A variant spanning ≥2 shots gets its own registered entry; a one-shot variant may be a written deviation note that must include override language ("this shot governs, overriding the reference"), or the model adds instead of replacing and the prop appears twice.
- **Material-form declaration** at the top of every delivery: M0 text-only (no image numbers) / M1 numbered placeholders + a wiring sheet / M2 real locked images. Anchors must point at what they claim: never claim "verified against the image set" for images never seen — a false verification claim is a fatal (P0) defect.
- **Wiring sheet** （素材接线单）: one line per reference — number → purpose → which shot it hangs on → what it controls / what it does NOT control.

**Character boards** (when boards are generated): two mutually exclusive formats — 16:9 four-panel (one clear face close-up + front/90°-side/back full-body with faces unrendered, head-to-shoe in frame, head-body ratio fixed ≈7–7.5, full-body panels ≥90% of frame height) or 3:2 eight-panel collage (left ≈58% three full-body views, right ≈42% five details incl. the one memorable feature). Both: a bottom detail strip ≤6% of height carrying a voice-print waveform (visual anchor only) + the ≤8-word English voice tag — the only text allowed anywhere on the board.

## P3 — Storyboard

- Shots carry stable **SHOT- IDs**: reorder or micro-adjust → keep the ID; insert a new shot → new ID, old IDs never renumber; split a shot → the half keeping the original start keeps the ID; merge or scrap → retire the ID forever, never reuse.
- Each shot is written **start state → action → end state**: positions, posture, prop hand-offs; action volume must fit the shot's seconds.
- **First-frame prompts freeze only the start instant.** A tail-frame prompt is added only when the ending composition must be locked. Same-camera follow-ups may derive from the previous shot's confirmed first frame by edit instruction.
- Reference slots distinguish **REF-** (a real image that exists) from **PLAN-** (placeholder for an image an external tool will supply): per shot at most one start-frame and one end-frame reference, and an end-frame reference requires a start-frame reference. Only real REF- slots are production-ready.
- Every script scene must be covered by shots; a deliberately skipped scene is declared up front (`未拍场次：…`), never silently dropped.
- Shot durations are dialogue-timing-aware (see Speech checks); when the target model is undecided, use conventional 2–6 s and keep working — do not stall asking.
- Blocking: for 3+ characters or complex space, write one scene-level blocking statement （场景站位） per scene; simple two-person scenes carry positions inside each shot's start/end states. Respect the 180° axis, eyeline match, and action match within a scene; an action already completed is never re-performed (write the result state; a repeat needs a stated motive).

## Dialogue: naturalization + speech-rate check

- **Address ledger** （称呼台账）: how A addresses B is a function of identity × relationship × occasion × emotion. Log current form + the event that triggers any change + forbidden forms. Within a phase, address is stable; changes need a story event. Different speakers address the same person differently — cover the names and you should still know who is speaking.
- **Naturalization pass** (before any prompt is written): modern settings purge written-register filler （是否/因此/从而/鉴于/予以/以及/然而/进行…); period settings purge modern intrusions. Humanize with the four crumb-scatter techniques — self-interruption, trailing off, echo repetition, sentence-final particles — plus answering-aside and subtext. Scan for the mechanical tells: expository dialogue, one-voice-fits-all, long particle-free sentences. The pass runs build-card → per-line diagnosis → per-line rewrite → pass-card; downstream stages report problems but never edit lines themselves — line changes go back through this pass, and locked lines are preserved verbatim.
- **Speech-rate check** (every line, before prompting): count pronounceable characters only; punctuation adds pauses (comma ≈0.1–0.3 s, sentence end ≈0.3–0.6 s, emotional beat 0.6–1.0 s). Four tiers: slow-emphasis 2.5–3.5 / standard 3.5–5 / fast 5–5.5 / rapid 5.5–7 chars·s⁻¹ (>7 needs explicit sign-off). **Judge by the fastest tier**: chars ÷ 7 + pauses ≤ shot length means it fits — never condemn a line using the standard-tier midpoint. A single line >24 chars splits across 2–3 shots, text preserved verbatim. After a punch line, add a 0.3–0.8 s no-dialogue reaction shot.
- **Density, both directions**: ceilings (2 s ≤6 chars / 3 s ≤10 / 4 s ≤15 / 5 s ≤20 — over → split the shot); floors (dialogue scenes ≥2.0 chars·s⁻¹ and ≥6 speech turns per 15 s; mixed scenes ≥1.2; fight/empty scenes exempt, though an empty shot may carry a sound bridge). Fix thin dialogue only via OS inserts, splitting lines into exchanges, or giving the other party a retort — never by padding with rhetoric. Deliberate silence/verdict scenes are exempt when the scene intent is declared.

## P4 — Prompt lint (text-level, run per segment)

Adapted from the C1–C41 criterion families; run per segment, never on a whole multi-segment draft at once (errors accumulate):

- **Structure/budget**: segment duration ≤ model cap; shot count sane; timeline has no gaps or overlaps; character budget per segment respected; aspect ratio consistent in all three places it appears; all required sections present.
- **Checker sanity**: if a check parses zero shot lines or zero blocking statements, the CHECK has failed, not the draft — a silently-dead checker reporting green is more dangerous than a false FAIL. A PASS must be believable.
- **Rhythm**: single shot >6 s warns; shot lengths must vary (one repeated value ≥70% of shots warns); never stretch to fill time — a total 25% shorter than nominal is acceptable.
- **Sound/picture**: OS/VO shots show the speaker's mouth closed; performance words describe muscle and body, not emotion labels ("开心/愤怒" are not directions); dialogue-mechanical flags are reported, not auto-edited.
- **Character ledger**: everyone named in a blocking statement appears in-frame at least once per segment or is written out; background anchors bound; cross-segment position drift compared; new characters get an entrance; one anchor subject per shot against clone-faces; asset state deviations must be declared; every cited asset has its asset section attached; group shots give each person a hand-task (no all-move, no all-frozen).
- **Locks & contracts**: style lock never exceeded; the forbidden-items list lives in exactly one place, ≤6 items; delivery contract checked separately from grammar (did we deliver every promised piece?); retired old-format residue purged.
- **Negative-prompt principle**: models are insensitive to negation but sensitive to word roots — a banned concept's root word appears **zero** times. Fix by (1) rewriting as a positive description, (2) subject-first phrasing, (3) removing the trigger (a reflective prop never co-occurs with the light source; write the material's true color only).

## P5 — Gates before delivery (G1–G8, condensed)

1. **Rhythm tier**: a long segment with only 1–2 shots must hit a declared slow-rhythm function.
2. **Dialogue time**: chars ÷ rate + pauses vs shot length, for every line.
3. **Segment character budget** by model tier; compress in fixed order — delete management talk → delete low-value suffixes → merge duplicate restrictions → shrink vague adjectives → consolidate control points. Never delete a hard lock to save characters; still over → split at a shot boundary.
4. **Feedable semantics**: no AI-handoff talk inside prompts ("接下一段" becomes a visible action or an end state); parameters live outside the prompt body; transition terms stay in the storyboard layer — the prompt body describes how the picture connects.
5. **Reference grouping**: cut groups at story beats first, then enforce duration ≤ segment cap, asset count ≤ cap (≤9 is steadier in practice), and asset isolation — the same character in different forms/ages/outfits never shares a group.
6. **Numbering consistency**: every reference number used in text is defined in the wiring sheet, with one job each.
7. **Material-form consistency**: header declares the M-tier; M0 uses zero image numbers; M1 ships its wiring sheet; no number outside the sheet; no false verification claims.
8. **Blocking scheme**: exactly one scheme per project (template+white-model pair, or single isometric board) — never mixed, numbers never cross-used.

Disposition: FAIL must reach zero before delivery; every WARN is fixed or carries a written judgment. Defects tier as **P0 fatal** (over-duration, altered locked lines, face/costume drift, axis jump, anchor without a referent, false verification, form breach) → rebuild; **P1 structural** → auto-fix; **P2 aesthetic** → suggestion.

## Seams between segments

Four seam types, chosen at P0: ① end-frame freeze (last shot's final second freezes hard, with a 0.5 s settle window before it; the frozen frame seeds the next segment) ② camera-change hard cut (keep 0.5 s of interface slack; change shot size too) ③ empty-shot bridge (emotion / sound / time-space uses; rationed per episode, use carefully in fast vertical drama) ④ technique transition (≤3 per episode, each with a statable narrative intent).

Three seam laws: **shot-size continuity** (previous segment's end size → next segment's start size, same tier or one tier apart unless a visible transition device is written); **entrance/exit law** (any change in who is present between adjacent segments is accounted by entrance, sound-first, empty shot, or end-shot transition); **bridge declaration** (end reaction shot / sound leading in / time anchor / declared deliberate hard cut — one of the four, always; the lint only blocks "never thought about it").

Across segments is an editing relationship, not continuous blocking: the tail of segment N plants a hook for segment N+1's entrance (silhouette, eyeline, sound preview).

## After any change: re-verify

Local check → seven-way ripple scan （伏笔 / character / information load / causality / asset anchors / duration / aspect) → full gate re-run. A change ships with its re-verification note attached; no note = not done. Cross-project contamination check: placeholder phrases, old-format rollbacks, another project's palette or plot promoted into this project's canon, tool metadata leaking into text — all purged; long-term settings come only from project files or the user's confirmation.

Audio levels for the eventual mix: dialogue 0 dB > SFX −6 dB > BGM −14 to −18 dB. Dialogue is never masked.

## Fit and boundaries

- This is the pre-production front end for the user's paused comic lines （胖虎 series), any future short-drama restart, and format study from `reference_video_teardown`. Production itself runs on his existing pipelines and rules (free-only, locked persona discipline, frame QC).
- The mystery channel's narration scripts are served by `long_form_narrated_video`; use this skill when a script needs acted scenes, not narration.
- No bundled scripts from either source were imported; the lint and gates above are checklists Muse runs by reading, per the no-blind-execution rule.

## Sources and credit

- Suite structure (assets/storyboard split, fixed-vs-state separation, era lock, mandatory voice entries, stable SHOT- IDs, first-frame discipline, REF-/PLAN- slots, light vs formal modes): adapted from zenstory-ai/drama-skills (github.com/zenstory-ai/drama-skills, MIT).
- Opening locks, asset-ledger field discipline, character boards, address ledger + naturalization + speech-rate/density checks, C1–C41 lint families, G1–G8 gates, seam laws, negative-prompt root principle, re-verification: adapted from manju-laoli-skill by lixiaoxiao9888-create (github.com/lixiaoxiao9888-create/manju-laoli-skill, MIT) — methodology only; its Seedance-locked seven-part prompt format was NOT imported.
