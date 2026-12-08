# Game Dev Studio

A one-person AI game studio for **small, shippable games**: concept → one-page design doc → playable web prototype → automated playtest acceptance → itch.io-ready export. Web-first, because a browser build is instantly playable and shareable, and it is the format the user's mid-term itch.io monetization plan sells. This skill is the whole kit — engine depth lives in the upstream repos routed at the bottom; do not bulk-import them.

**In-house assets this skill reuses (don't reinvent):**
- Art direction / character locks / sprite sheets → `image_prompt_craft`, `frontend_image_direction`, `mascot_logo`.
- Music & SFX → ACE-Step local generation via `ace_step_craft` (loopable BGM, jingles); keep the free-only rule — no paid generation APIs without the user's explicit budget.
- Video capture of gameplay for trailers/promo → `video_sound_mix` / `code_animation_briefing` as needed.

## The pipeline

### 1. Concept intake (one round of questions)
Ask one round only, each question with a default so "你定" works: genre/core loop, how it should *feel*, look (2D/3D, art style), difficulty, win/lose goal, session length. If the idea is vague ("a racing game"), offer 2–3 one-line pitches first and let the user pick. *(Adapted from Claude Code Game Studios' `/prototype` intake, MIT.)*

### 2. One-page design doc — `design/game-brief.md`
One page, no more: the user's own words for the idea kept verbatim, the look, **the first minute** (what the player does and sees in minute one), the core loop, the challenge curve, feature list split into *this build* vs *later*, and the acceptance lines (see step 5 — every brief line becomes a checkable claim). The user approves or edits the brief before any code. No brief, no build.

### 3. Engine pick (decide once — a switch later is a rewrite)
Default by shape of game:

| Shape | Default | Why |
|---|---|---|
| 2D action / platformer / arcade | **Phaser** (web) | Mature 2D framework, physics/animation/input out of the box, huge example pool |
| 2D that is mostly text, cards, panels, UI | **Plain HTML/DOM + canvas** | Type and CSS are the art; fastest to build and style |
| 3D / shader-driven look | **Three.js** (web) | Renderer only — you wire physics (Rapier) and UI (HTML overlay); smallest bundle, deepest control of the look |
| 3D leaning on engine systems (physics, particles, GUI) | Babylon.js (web) | Full engine in the box, heavier bundle |
| Desktop game the user will keep developing | **Godot 4** | Dedicated 2D engine, text-based scenes/scripts an agent can read and diff; GDScript for editor-kept projects, C# when compile-time type-checking matters |

Ask the user when the brief leaves it open — the engine decides what they end up holding. Check what's already installed before recommending (`node --version`, `godot --version`); a close call goes to what's present.

### 4. Prototype build
Build the brief's *this build* list only, in a self-contained web project (`prototypes/<name>/`, Vite + TypeScript once it grows past a single file). Rules from the studio floor:
- Every figure drawn or generated — **no emoji as art**, no cloning an existing game's assets or layout.
- Not trivially easy: the challenge line in the brief is a floor, not a suggestion.
- All tuning values (speeds, spawn rates, prices) in data files, never buried in code — this is what makes later balancing and the tweak panel possible.
- After the user likes it: one feature per sitting, built → accepted (step 5) → committed, same seeded run replayed after each feature so regressions show.

### 5. Acceptance loop — automated playtest & screenshots (mandatory before handover)
The agent plays before the user does. *(Method adapted from Claude Code Game Studios' checked-handover and godogen's capture recipes, both MIT.)*

1. Serve the build; drive it in headless Chromium (Playwright or `google-chrome --headless`) with **scripted inputs**: the keys/clicks of the first minute, plus start/pause/restart.
2. **Gate on a ready flag** the game sets after first frame + assets loaded — screenshotting earlier yields misleading blank frames.
3. **Verify the renderer is real**: read the WebGL `RENDERER` string; if it says SwiftShader / llvmpipe / lavapipe, the capture is software-rendered — say so, don't trust colors or frame rate from it.
4. Screenshot the key states: title, first gameplay, mid-action, fail/win, pause, any UI-heavy screen.
5. Check each screenshot and the console: page errors, black/frozen frames, text too small / overlapping / off-screen, UI elements colliding. Fix findings in **one** repair round, then re-capture.
6. Audit the brief: mark **every line** of `game-brief.md` as *built*, *missing*, *broken*, or *not assessed* (couldn't be checked headlessly) — from the screenshots and code, not from memory.
7. Hand over with a short card: what passed, what is still broken, what was guessed — and the honest closing line **"Not yet played by a person."** The user's play is the real test.

For video capture (trailers, progress clips): give the game a capture mode — a query flag that stops the live loop and exposes a step hook advancing one fixed 1/30 s step per call; shoot after each step, then `ffmpeg -framerate 30 -i frame_%04d.png -c:v libx264 -pix_fmt yuv420p out.mp4`. Never record the live loop on an interval — the clip comes out sped-up and stuttering.

### 6. Cut & polish (before calling it finished)
Run a cut pass: propose what to cut, list the polish items (juice, sound pass, difficulty pass), and set the ship date. A small finished game beats a large half one. *(Adapted from Game Studios' `/cut`, MIT.)*

## Studio hats — worn in sequence, one at a time
Distilled from Claude Code Game Studios' 49-agent roster (MIT) down to the seven hats a solo production actually needs. Announce the hat when a phase changes hats; each hat reviews the previous hat's output before its own work starts.

1. **Producer** — owns the brief, scope split (this build vs later), milestone order, risk list. Kills scope creep.
2. **Game designer** — core loop, systems, progression/economy numbers, difficulty curve; writes the brief's challenge line.
3. **Art director** — locks the visual target (one reference image + palette) before assets are made; assets are produced as *families* against that lock, not one-off generations. (Routes to `image_prompt_craft`.)
4. **Lead programmer** — architecture, code roots, data-file discipline, review of gameplay code.
5. **Gameplay programmer** — features, input, physics feel, AI behaviors.
6. **Audio director** — music/SFX list per state and event; routes generation to ACE-Step (`ace_step_craft`); loops must actually loop (check the seam).
7. **QA lead** — owns step 5: test script, screenshot checks, brief audit, handover card. Nothing ships around QA.

## Engine traps that fail silently (from godogen, MIT — read before debugging)
- **Three.js color space**: self-loaded textures default to `NoColorSpace` — set `colorSpace = SRGBColorSpace` on color maps or everything renders washed out. The glTF loader tags its own.
- **Three.js physical lights**: point/spot intensity falls off with distance²; values copied from old examples leave the scene near-black. A directional light's shadow camera spans ±5 units by default — size it to the play area or shadows stop mid-screen.
- **Rigged clones**: `clone()` on a skinned GLB stays bound to the original's bones. Use `SkeletonUtils.clone()`.
- **WebGPU fallback**: `WebGPURenderer` silently falls back to WebGL2 with only a console warning — check `renderer.backend.isWebGPUBackend` before trusting a capture of a WebGPU-only effect.
- **Canvas reads**: `canvas.toDataURL()` returns blank unless called right after `render()` in the same task, or `preserveDrawingBuffer: true` is set.
- **Godot C#**: needs the .NET ("mono") build and `GodotSharp/` sitting *next to the binary that runs*; a `godot` symlink on macOS can hang on a modal that `--headless` cannot dismiss — use a wrapper script. GDScript type errors fail only at runtime, on the path that runs.
- **Versions**: every toolchain here moves faster than training data. Resolve "latest stable" at install time from the release page/API or package manager — never from memory. On an existing project, keep the versions it pins.

## itch.io web export checklist
- [ ] Production build with the tweak/debug panel and dev files stripped (ship the clean copy, keep the working copy).
- [ ] Single self-contained folder; `index.html` at the root; total size sane for browser play (itch.io web games load in an iframe — test it framed, not just top-level).
- [ ] Keyboard focus works inside the iframe (click-to-focus prompt if needed); no `SharedArrayBuffer`-dependent features unless the page is served with COOP/COEP headers itch.io doesn't provide — prefer builds that don't need cross-origin isolation.
- [ ] Loads on a cold cache in reasonable time; assets compressed; no external requests to localhost or dead CDNs.
- [ ] Viewport/resolution set for itch.io embed (match the game's native size; enable itch's fullscreen button).
- [ ] Page copy ready: one-line hook, 3 screenshots from the acceptance captures, controls list, "made with AI assistance" disclosure where the storefront asks.
- [ ] Play the uploaded build once on the live itch.io page before announcing — the embed is a different environment from the dev server.

## First-project setup (do NOT pre-install)
Nothing is installed by this skill. When the first game project starts: install Node LTS (web engines) and/or Godot's current stable per the engine pick, resolving versions at that moment (godogen `setup.md` is the reference); add Playwright + Chromium for the acceptance loop; ffmpeg for capture encoding. Free and local only, per the user's standing rule.

## Upstream routing — depth on demand
| Need | Go to | License |
|---|---|---|
| Full studio workflow: 49 role agents, 75+ workflow skills (briefs, stories, balance checks, release) | [Donchitos/Claude-Code-Game-Studios](https://github.com/Donchitos/Claude-Code-Game-Studios) | MIT |
| Engine-specific skills for 12 engines (Godot, Unity, Unreal, Phaser, three.js, PixiJS, Bevy…) + task router; art-direction & asset-production workflow | [gamedev-skills/awesome-gamedev-agent-skills](https://github.com/gamedev-skills/awesome-gamedev-agent-skills) | Apache-2.0 |
| Engine-choice traps, headless capture recipes, local asset-gen tooling (Godot / Bevy / Babylon / three.js / HTML) | [htdt/godogen](https://github.com/htdt/godogen) | MIT |
| Music generation (already in-house) | ACE-Step — `ace_step_craft` skill; upstream [ACE-Step](https://github.com/ACE-Music/ACE-Step-1.5) | MIT |
| 3D models from a single image | [microsoft/TRELLIS.2](https://github.com/microsoft/TRELLIS.2) | MIT |
| Driving Blender from an agent (MCP) — **link only, not adapted** | [ahujasid/mcp-for-blender](https://github.com/ahujasid/mcp-for-blender) | GPL-3.0 |
| Automated browser playtesting | [microsoft/playwright](https://github.com/microsoft/playwright) | Apache-2.0 |

## Credits
Pipeline shape, intake, checked handover and cut pass adapted from **Claude Code Game Studios** by Donchitos (MIT). Engine-choice method, silent-failure traps and capture recipes adapted from **godogen** by htdt / Alex Erm (MIT). Engine-skill index structure surveyed from **awesome-gamedev-agent-skills** by Abhishek Barali / gamedev-skills (Apache-2.0). Adaptations are original rewrites fitted to this user's workflow, not copies of upstream skill files.
