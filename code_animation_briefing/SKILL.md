# Code Animation Briefing

How to brief an AI agent to make motion graphics as code (single HTML file: Canvas, SVG, Three.js) — and how to judge and iterate the result. Use when a visual needs to be *drawn* rather than generated: lyric-visualizer scenes (`lyric_visualizer`), animated explainers for the tech tutorial channel, logo stings, kinetic type, interactive toys. The techniques are model-agnostic.

## Core moves

- **Brevity with conviction beats long specs.** The best briefs are one or two sentences of confident art direction: "A looping infinite-zoom through vintage collage landscapes, After Effects style." Write like a creative director giving a brief, not a requirements doc. Hedged prompts produce hedged output — commit to the vision; revise after.
- **Persona framing.** Open with who the model should be: "Pretend you are a world-class motion designer" / "You are the senior motion designer and front-end engineer for this project." One line lifts output quality — it activates professional craft (timing, easing, composition) instead of tutorial-level code.
- **Define the negative space.** Say what the piece is *not*: "This is not a generic SaaS explainer. This is not a feature walkthrough. This is not a template animation." Three "NOT" lines do more work than three paragraphs of positive description — they prune the model's most likely (and most boring) defaults.
- **Reference stacking.** Combine 2–4 references with ×: "Apple product launch film × premium fintech × editorial motion design × restrained product presentation." Each reference contributes something — pacing from one, palette from another, restraint from a third. The model interpolates into something directed rather than generated.
- **Specify the desired reaction.** End the brief with the feeling: "The desired reaction is: 'Wait, that was all code?'" Emotional targets guide thousands of micro-decisions (pacing, reveals, holds) better than technical specs.
- **Block the scene like a script.** For narrative pieces, write camera positions, cuts and timing: "25 seconds, seven cuts between two cameras: OUTSIDE looking at the window, INSIDE looking out." Explicit cuts force rhythmic structure freeform prompts never produce.
- **Format first, art second.** State delivery format up front: "Single HTML file, 9:16, 15 seconds, no build step." Format constraints are the difference between a cool demo and a shippable reel. Name the target surface (reel, hero background, slide) so timing and composition match it.
- **Interview before generating.** For complex pieces, instruct the model to ask for inputs first: brand colors, the 8–12 states or beats, required aspect ratios. A prompt that interviews you produces dramatically better output than one that guesses.
- **Keep it dependency-light.** Vanilla Canvas or SVG with no build step unless Three.js is needed. A single file you can open in a browser and screen-record beats a project you can't run. For 3D, name Three.js explicitly; for crisp vector motion, name SVG + GSAP. Naming the stack removes a decision; leaving it open invites a better one.

## Workflow

1. **Start from a result, not a blank page.** Find an animation whose *style* matches. Describe that style in the reference stack.
2. **Write the 2-sentence brief.** Sentence one: persona + what it is. Sentence two: format. Add negative-space lines and a desired reaction if the brief needs teeth.
3. **Generate the draft.** Judge the *structure* (pacing, composition, beats), not the polish.
4. **Iterate with directional tweaks.** "Slow the zoom 30%." "Switch to warm neutrals." "Hold the final frame two seconds." Small, specific directions work because the model can see the structure it built. Never rewrite the whole brief — you'll lose what worked.
5. **Do 2–3 feedback rounds, then stop.** The viral pieces averaged one prompt plus two rounds. Past round three you're polishing taste, not fixing structure — and taste is faster to adjust in code yourself.
6. **Ship it.** Open the file, screen-record at the target aspect ratio, trim the ends. Prompt to posted reel can be under an hour.

## Common pitfalls

- **The hedging brief** — "Maybe something like, if possible, a nice animation…" Commit in the prompt; revise after.
- **Specifying everything except the feeling** — detailed tech specs with no emotional target produce correct, lifeless motion. Always include the desired reaction.
- **Chasing pixel-perfect remakes across models** — a different agent interprets the same prompt differently. Treat prompts as creative seeds, not deterministic recipes.
- **Skipping the format line** — no aspect ratio, no duration, no delivery format, and you get a 4:3 demo when you needed a 9:16 reel.
- **Over-building the stack** — Three.js + GSAP + shaders for a kinetic-type piece. Match the tech to the job; the simplest stack that renders the vision wins.
- **Ignoring reduced motion** — if the piece will live on a website, plan a static/faded fallback for `prefers-reduced-motion` from the start.

## Sources and credit

- Persona framing, negative space, reference stacking, desired reaction, scene blocking, format-first, interview-before-generating, dependency-light, iteration loop: adapted and reworded from `viral-animation-prompting` in github.com/aicodedecode/awesome-muse-skills (`skills/`, covered by the repo's **MIT** license). Internal use.
- This is a prompting method, not a tool wrapper: it assumes the agent writes the code and the user screen-records the result. It pairs with `lyric_visualizer` (code-drawn song visuals) and `frontend_image_direction` (anti-slop rules for generated imagery).
