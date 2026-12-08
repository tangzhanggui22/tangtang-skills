# Frontend Image Direction

Generate design reference images for websites and mobile apps — the visual direction pass before (or instead of) building the real thing. Use for landing-page and product-site section comps, app screen sets and onboarding flows, and design references for the user's Spaces and web artifacts. The output is images that a builder (human or Muse) can implement from, not finished code.

Two laws govern everything below:

1. **One unit, one image.** A web section gets its own horizontal image; an app screen gets its own screen image. Never collapse a page into one tall image or a flow into one collage board — the detail dies and nothing in it is implementable. Generate sequentially, labeled ("Section 2 of 6: Features", "Screen 3 of 5: Sign up"), until the set is complete.
2. **Lock a design bible before the second image.** Every set shares one product world; screens and sections must not drift into different products.

## The design bible (lock first, reuse verbatim)

Write it down before generating image two, and restate the relevant parts in every prompt:

- Platform mode (web / iOS-native / Android-native / neutral cross-platform)
- Palette logic (base, accent, neutrals — one dominant palette) and typography mood + scale rhythm
- Spacing system, corner-radius language, shadow language
- Component family: buttons, cards, lists, navigation model, icon style
- Surface/texture treatment and image treatment (grade, framing, materials)
- Device-frame style and scale (mobile sets)

Variation is allowed in composition, emphasis, image placement, and tempo — never in product identity, design system, or core spacing logic.

## Web sections

- Defaults when the count is unstated: landing page → 6 sections; full website/marketing site → 8; product page → 6. One section requested → one image.
- Every image horizontal (16:9 or 21:9 for the hero, 16:10 for narrower sections).
- Mix section ambition deliberately: some large and art-directed, some mini and mostly negative space, some medium editorial blocks. Uniform slabs read as a template.
- **Hero discipline:** the left-text/right-image hero is the most overused AI pattern — reach for it last. Prefer, as the brand fits: centered over a background image, bottom-left or bottom-right over image, stacked center, image-as-canvas, off-grid editorial, or inverted classic. Headline large and short; graphic restraint — no decorative clutter competing with the type.
- Continuity across sections: same palette and accent logic, type family and scale, CTA family, radius language, image treatment, and copy voice. A viewer scrolling the frames must read one site.

## Mobile screens

- Generate exactly as many screens as the flow needs — onboarding, auth (sign-in / sign-up / recovery as separate states when useful), and app concepts get real sets, never one hero mockup. Multiple readable screens beat one compressed board with tiny text.
- Screens form a **logical flow** in a believable order, not a pile of unrelated views.
- First screen stays clean: one job, one focal point. Respect safe areas and system regions; navigation follows the platform's conventions.
- **Never crop a detail view out of a larger generated image.** A settings view or a card close-up gets a fresh standalone generation in the same design language, optimized for readability.
- Keep text on screens large enough to read; fake micro-copy and unreadable labels fail the set.

## Anti-slop rules (both)

- No purple-blue fintech gradients by default, no purposeless glass cards, ambient blobs, fake neon, or glossy surfaces without hierarchy.
- No dashboard spam: repeated stat cards, chart inserts, avatar rows, pills, badges, and toggles with no product reason.
- No cloned screens in a flow and no giant empty cards with weak content.
- Copy is real and specific to the product. Ban filler lines ("elevate your life", "unlock your potential", "seamless control", "next-gen", "smarter than ever") and fake-brand slop names (Acme, NovaCore, Flowbit…). Use the user's actual product name and plausible real content.
- Vary deliberately: run a variation pass over theme paradigm, typography character, structure bias, image art direction, surface treatment, and signature components so two sets for different products never come out as the same template recolored — but within one set, the bible wins over variation.

## Prompt shape

Per image, one prompt stating: the unit ("Section 3 of 6: Pricing" / "Screen 2 of 5: Onboarding — value prop"), the bible items it must honor (palette, type mood, radius, component family, image treatment), the layout idea in one or two sentences, the exact short copy (headline and labels spelled out — keep it sparse and legible), and the anti-slop constraints. Generate, check the set side by side for bible drift and text legibility, and regenerate the drifting unit fresh — never patch by cropping.

---

*Adapted from [Leonxlnx/imagegen-skills — skills/imagegen-frontend-web and skills/imagegen-frontend-mobile](https://github.com/Leonxlnx/imagegen-skills) (MIT License), merged and condensed for this workspace.*
