# Mascot Logo

Design a channel or product mascot that works as a logo: an extremely simplified, cute personified character that stays recognizable at 32×32 pixels. Use for a mascot mark for the DJ Nana Dance channel, the tech tutorial channel, or any product the user ships. This is the mascot counterpart to the brandkit board skill — use this for the character itself, that one for the full identity board.

The governing idea: a mascot logo is a symbol, not a character illustration. Every decision below serves recognition at favicon size.

## Workflow

1. **Fix the subject and context first.** If the user named a subject, keep it. If not, infer three directions from the product/channel itself (what it does, who it serves, how it should feel) — each direction tied to a different product attribute, never three arbitrary animals.
2. **Propose before generating.** Present the three directions in one line each — `<subject> — <product connection> — <defining silhouette>` — and propose a batch of six candidates (two variants per direction; or six variants of one direction if the user picks one). Generate after agreement, unless the user already said to proceed.
3. **Generate each candidate as its own full square image.** Never ask the model for a contact sheet or grid. Do not use earlier candidates as image references when testing whether the prompt alone reproduces the design.
4. **Deliver the whole batch as drawn.** Generation is a stochastic draw, not a conformance test: do not rank, filter, auto-retry, or post-process candidates. Refinements happen only when the user asks for another draw.

## Complexity budget (the heart of the method)

- One dominant continuous outer silhouette built from roughly **4–7 large basic shapes**. Any shape that doesn't carry identity, expression, or recognition gets merged or deleted.
- **At most one species-defining feature** — one pouch beak, one pair of curled horns, one broad visor.
- **At most two broad internal color regions.** Face = two eyes, plus one tiny mouth only if the expression needs it. No eyebrows, highlights, nostrils, texture, outlines, or decorative marks.
- Delete repeated detail: feathers, scales, fur tufts, buttons, screws, numbers, labels.
- Favor a large head, compact baby-like proportions, soft cheeks, widely spaced simple eyes, calm friendly expression.
- Test: readable as a black silhouette, recognizable at 32×32. Any feature that disappears or turns to noise at that size gets enlarged, merged, or removed.

## Shape, color, composition

- Thick, rounded, weighty contours. **No sharp corners or pointed tips** — ears, beaks, tails, antennae all end blunt and rounded. Show both members of paired features (ears, horns, wings).
- **Exactly three semantic colors in the whole image:** two character colors + one solid background color. Character colors live in broad purposeful masses; reuse them for facial marks. Choose the background independently; mute it slightly (lower saturation) unless the user wants vivid, but keep it clearly chromatic — never gray or muddy.
- The character sits upright, **emerging from the lower-left corner**, filling ~85–95% of the square. Cropping at the bottom/left edge is welcome; never center or bottom-center unless explicitly asked.
- Background is one solid uniform color — no scenery, texture, halo, vignette, or lighting variation.
- Keep the treatment graphic and flat-clean, with at most an almost imperceptible hint of depth. Never clay, plush, inflatable, or photoreal rendering.
- Generate a direct 1:1 square (~1536×1536 requested; accept the model's native square output rather than resampling).

## Prompt skeleton

Build the generation prompt in this shape (adapt the bracketed parts):

```text
Create one complete full-bleed 1:1 square image.
Background: fill the entire square with solid [background color], visible in every open area and the corners not occupied by the character.
Subject: one extremely simplified, cute [subject] character, reduced to one soft rounded continuous silhouette and one defining feature: [feature].
Complexity: only 4–7 large basic shapes, at most two broad internal color regions, two simple eyes, [one tiny mouth if needed]. Remove every nonessential line, outline, anatomical detail, texture and decoration. Readable at 32×32.
Color: exactly three semantic colors — two character colors ([color A], [color B]) in broad masses, reused for facial marks, plus the background. Background saturation slightly lowered unless vivid is requested.
Composition: character upright, emerging from the lower-left corner, filling 85–95% of the square; bottom/left cropping welcome; both paired features visible; never centered.
Style: simplification and cuteness first — large soft forms, compact proportions, thick rounded contours, ultra-clean graphic treatment, an extremely subtle hint of depth only.
Constraints: no text or watermark; no borders, frames or cards; one character only, no extra subjects or scenery; no fragile lines, sharp tips, tiny details; no photorealistic material, glossy hotspots, strong 3D rendering or cast shadows; background solid and uniform.
```

Notes on delivery of constraints: for modern instruction-following models (GPT Image, Nano Banana family), keep the exclusions as the natural-language `Constraints:` line inside the prompt. Only use a separate negative-prompt parameter when the model actually exposes one — never duplicate the same exclusions in both channels. Never describe the image inside the generation prompt as a "logo", "brand mark", or "app icon" — that wording degrades results; the use case belongs in the conversation, not the prompt.

## Report

For each batch, report every candidate's label (A1, A2, B1…), direction and rationale, the color mapping, the exact prompt used, and the saved path. Present all results together.

---

*Adapted from [s1dashu/ip-as-logo-skill](https://github.com/s1dashu/ip-as-logo-skill) (MIT License), condensed and reworded for this workspace.*
