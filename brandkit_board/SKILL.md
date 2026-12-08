# Brandkit Board

Produce a premium brand-identity board as a single generated image: logo system, color system, typography, and applications presented like a serious identity studio's guidelines deck. Use when a channel or product needs a coherent visual identity — DJ Nana Dance channel branding, the tech tutorial channel, or a product the user launches. For a mascot character itself, use the mascot logo skill; this skill builds the world around the mark.

A brand kit is a visual argument for why the brand exists, not decoration. Every board must answer: what does this brand represent, what is the core metaphor, how does the logo express it, how does the system scale across screen/print/detail, and why does it feel ownable?

## Flow

1. **Intake — new, extension, or refresh?** Decide from the user's stated intent, not from whether assets happen to be attached. Reuse anything already provided; ask at most one short question covering only what's missing (existing logo/wordmark, palette, typography, mood references). Mood references alone are not an existing identity.
   - *From scratch:* full flow below.
   - *Existing brand:* reuse the supplied logo, name, colors, and type consistently; never invent replacements or reinterpret the mark. Develop only the missing parts, and only within the requested scope for a refresh.
2. **Strategy before pixels.** Work out, in writing, before prompting: category, audience, product function, emotional promise, cultural position, trust level, visual world, the symbolic metaphor, and what the brand should avoid. Symbol choice follows the metaphor — e.g. developer tool → cursor/frame/bolt/scaffold; AI assistant → spark/orbit/node; security → shield/eye/seal; voice → waveform/orb; luxury/editorial → monogram/seal/emboss. Never pick symbols randomly.
3. **Logo concept (only when a new mark is needed).** Use at most two of the five methods:
   - *Monogram + meaning* — the initial fused with the metaphor, using negative space, cuts, or folds (never a plain letter icon).
   - *Product action* — the product's main verb turned abstract (build → frame; protect → boundary; speak → waveform).
   - *Metaphor fusion* — two meaningful ideas reduced into one readable mark (owl + drone vision, moon + waveform).
   - *Negative space* — a hidden arrow, protected center, cutout initial, internal path.
   - *Construction geometry* — circles, diagonal cuts, grids, modular blocks, orbital paths; one board panel shows the construction logic.
   The mark must be simple, memorable, symbolic, scalable, and ownable — usable as icon, wordmark, badge, and pattern. Refuse: generic lightning bolts, random animals, fake luxury crests, copied famous marks, clipart icons, meaningless sparkles.
4. **Compose the board** (below), pick one visual mode, enforce color and text discipline, then generate.

## Board composition

Default: one overview image, **3×3 grid, 4:3 or 16:10**, clean gutters, consistent panel rhythm — quiet, functional, emotional, technical, atmospheric, detailed. Not every panel equally loud. Other layouts when they fit better: 2×3 cinematic deck, 2×2 compact concept, 1×3 brand strip, 4×2 contact sheet.

The nine default panels:

1. **Logo cover** — large mark + wordmark, minimal title, strong negative space.
2. **Logo construction** — geometry, grid, or negative-space logic (for an existing logo without documented construction, show variants/usage instead).
3. **Digital application** — browser chrome, app header, dashboard fragment, or app icon.
4. **Brand essence** — one short tagline, large type, sparse composition.
5. **Color system** — swatches, gradient strips, palette cards.
6. **Typography** — type specimen or primary/secondary pairing.
7. **Physical application** — card, badge, poster, label, packaging, or object mockup.
8. **Image direction** — one art-directed scene in the brand's visual world.
9. **System detail** — icon row, UI chips, pattern, or component strip.

Honor requested canvas dimensions over defaults; report the actual output size rather than promising unsupported dimensions.

## Discipline rules

- **Color:** one dominant palette — base + primary accent + secondary accent + neutrals. Accents must repeat across panels; one accent may carry the whole system. No random rainbow, no generic purple-blue AI glow.
- **Text:** very little, and large enough to render cleanly — brand name, one tagline, one URL or command, 2–5 panel labels, short UI chips. No paragraphs, no lorem ipsum, no dense fake body copy. Taglines short and specific ("Nothing random."), never buzzword soup.
- **Visual modes** (pick one per board): dark developer/builder, dark product/operator, dark nature/calm, dark security, light editorial/compliance, luxury/beauty/fashion, voice/communication, cultural/experimental.
- **Anti-generic:** no floating icon scatter, startup gradients, meaningless blobs, messy collages, fake tiny UI, inconsistent logo variants, cheap neon, stock-template boards, or corporate-slide feel. When in doubt, make it quieter, sharper, more intentional.
- **References:** assets the user identifies as their existing identity are source material to reuse exactly. Inspiration references contribute only layout rhythm, grid, spacing, type scale, density, and text amount — not content.

## Prompt assembly

Write one prompt for the whole board image. It must state: the brand strategy in one line (metaphor included), the chosen logo method and mark description, the layout (grid + what each panel holds), the palette by name, the visual mode, the exact short texts allowed (name, tagline, labels — spelled out), and the discipline rules above as constraints. Generate, inspect for logo consistency across panels and text legibility, and regenerate with tightened constraints if the mark drifts between panels — mark drift is the most common failure of this format.

---

*Adapted from [Leonxlnx/imagegen-skills — skills/brandkit](https://github.com/Leonxlnx/imagegen-skills) (MIT License), condensed and reworded for this workspace.*
