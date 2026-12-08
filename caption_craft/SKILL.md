# Caption Craft

Design and QC rules for burned-in captions on the user's narrated lines — snack shorts, poetry episodes, and any ffmpeg burn-in work. The craft model is adapted from HeyGen's embedded-captions system; the rendering here stays on the user's own pipeline (word-timed transcript → styled caption track → ffmpeg burn-in). No external platform, no per-clip rendering service.

## The caption model: drop / rail / emphasis

Every spoken phrase is one of three things:

| Kind | What | How it shows |
| --- | --- | --- |
| **drop** | Filler — um/uh, stutters, self-corrections | Not shown |
| **rail** | Ordinary spoken content, verbatim | The standard burned subtitle line — clean, readable, carries almost all text |
| **emphasis** | A promoted peak word or short phrase — the headline beat | Oversized styled treatment （花字-style): bigger, accent color, designed entrance |

Rules that make it work:

- **The rail carries the text; emphasis is scarce and earned.** At most one emphasis moment per beat/thought, never two on screen together, with a clear gap of plain rail between them. A 40-second clip usually earns 1–3 emphasis moments total; a longer narration about one per section.
- Among emphasis moments, at most one is the **apex** — the single biggest treatment in the clip. The rest stay minor.
- Emphasizing everything is the default mistake. If every word shouts, nothing does.
- For pure narration/voiceover where the words must read (snack, poetry), stay rail-first. Full-typography treatments are for mood pieces, not explainers.

## Timing rules (hard)

- Word timings must match the transcript within **80 ms**. A caption firing half a second off the voice destroys the effect; check timing before styling.
- Every caption stays on screen **≥ 0.5 s** — shorter is unreadable.
- A caption group's window must envelop its words: group start ≤ first word start, group end ≥ last word end. A late group start silently delays its first words.
- Never pack several spoken words into one caption entry with one timestamp — each timed word carries its own timing, even when words share a visual line.
- No two caption groups overlap in both time and screen region (text-on-text pileups). Default fix: hand off — earlier group ends before the next begins.

## Readability rules (hard)

- **Probe the caption region's luminance before choosing text treatment:**
  - under 60 → light text reads as-is;
  - 60–180 → add a scrim/shadow behind the glyphs;
  - over 180 → opaque text + scrim; never bare light text (light-on-bright washes out completely).
- Keep final contrast at WCAG level; if the palette fails, change the palette, not the footage.
- A face must never be fully covered by captions in any 0.3 s window.
- **Never grade, darken, vignette, or texture the footage to make captions work.** The picture ships untouched; captions are the only addition. Texture belongs inside a caption element, never over the whole frame.
- Do not animate letter-spacing or blur on word entrances (line-jump artifacts).

## Refusal gate — check before captioning

Refuse or fix first when:

- **The source already has burned-in captions or heavy text graphics.** A second caption system conflicts; ship the footage untouched or go back to the clean source. Detect with a 1 fps contact sheet (`ffmpeg -i in.mp4 -vf "fps=1,scale=160:-1,tile=10x5" sheet.png`) — burned text often appears only mid-clip, so three spot frames are not enough.
- **The audio is near-silent or speech-free.** Whisper hallucinates words over silence (classically "Thank you."); captioning fabricated words is worse than no captions.
- **The transcript is garbage.** Sanity-read it before authoring. Heavy accent or noise can transcribe into confident gibberish; retry once with a larger model, else refuse.
- **Multiple speakers or hard cuts** are present: split per shot/segment and caption each piece, or refuse the single-pass treatment.

## Preview before render (mandatory)

A full burn-in render costs minutes; previews cost seconds. Never discover layout problems in the final render.

1. Composite preview frames at each caption-group and emphasis window (≈2 s each): real video frame + caption layer exactly as it will ship.
2. Check the previews against the five failures geometry cannot catch:
   - **Washout** — light text over a bright region (window, sign, sky).
   - **Text-on-text** — captions over the scene's own text/graphics or over another group.
   - **Reading order** — on-screen order matches spoken order; the emphasis word does not sit below later words.
   - **Emphasis presence** — the apex reads as an event, not a floating label in a margin.
   - **Balance** — one coherent band/column, margins breathing, nothing clipped.
3. Positive bar: the frame should pass a poster test (works as a still), a one-glance hierarchy test (eye lands on the right word first), and a dead-air audit (no long caption-free gaps the script didn't intend).
4. For user-facing pieces, get a fresh-eyes review of the preview sheet (a subagent given only the sheet + this checklist, answering PASS or the specific fix per frame) — the author of a layout has confirmation bias about it.
5. Fix in the caption plan, re-preview, and render **once**, when previews pass.

## Fit with the user's lines

- Snack shorts （小吃推介）: rail carries the narration verbatim; emphasis reserved for the dish name and one taste peak per episode.
- Poetry episodes （古诗词）: rail-first, restrained styling; emphasis only on the line the episode's hook turns on.
- Dance/singing lines use their own production skills; this skill governs only caption design/QC where those lines burn text.

## Sources and credit

- Caption model (drop/rail/embed scarcity + apex), 80 ms timing rule, 0.5 s minimum, luminance probe bands, refusal gate, preview-before-render QA loop, non-negotiables: adapted from `embedded-captions` in heygen-com/hyperframes (github.com/heygen-com/hyperframes, Apache-2.0).
- Dropped in adaptation: the HyperFrames HTML/matting render stack and its self-update instruction (never import auto-update-on-load behavior), the identity catalog, and all HeyGen platform routing. The matte-occlusion "behind the subject" embed is noted as a possible future technique, not part of the current ffmpeg pipeline.
