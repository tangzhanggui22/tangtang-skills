# Video Color Grade

Color grading for video with ffmpeg — a finish step for dance episodes, concerts and tutorial footage. Use after the edit is locked and before upload. Free, local, no LUT purchases: grades are built from ffmpeg filters, and any external `.cube` LUT must itself be license-clean.

## Quick reference

```
PROFILES:       cinematic_warm | cinematic_cool | moody_dark | bright_clean | vintage_film | high_contrast | neutral
LUT FORMAT:     .cube (3D LUT) via the lut3d filter — apply LAST, on corrected footage
INTENSITY:      0.6–0.85 for subtle grades, 1.0 for full effect (start at 0.8, not 1.0)
SKIN TONE:      vectorscope should fall on the skin-tone line (~123° on the I-line)
COLOR SPACE:    BT.709 for web delivery; BT.2020 for HDR only
```

## Filter chain order

Apply in this order for predictable results:

```
1. normalize          (auto-levels, only if the source is flat/log)
2. colortemperature   (white-balance correction; 6500 = neutral, lower = cooler)
3. colorbalance       (shadow/mid/highlight color shifts)
4. curves             (contrast and tone shaping)
5. eq                 (final contrast/saturation/brightness tweak)
6. lut3d              (creative LUT — LAST, on corrected footage)
```

Core filters: `eq` (contrast/saturation/brightness/gamma), `colorbalance` (`rs/gs/bs` shadows, `rm/gm/bm` mids, `rh/gh/bh` highlights, range −1.0 to 1.0), `curves` (per-channel tone curves), `colortemperature`, `hue` (hue rotation/saturation), `normalize`.

## Profile selection

| Content | Profile | Intensity | Why |
| --- | --- | --- | --- |
| Dance Short, bright location | `bright_clean` or `high_contrast` | 0.8 | Punchy, reads on mobile |
| Concert, warm stage | `cinematic_warm` | 0.85 | Warmth builds the room |
| Concert, cool stage | `cinematic_cool` | 0.7 | Complements dark staging |
| Story / serious song | `moody_dark` | 0.6–0.7 | Atmosphere without crushing detail |
| Retro / nostalgic | `vintage_film` | 0.7 | Subtle faded look, not overdone |
| Tutorial / explainer | `neutral` | 1.0 | Accurate color matters more than mood |

**One grade per episode.** Switching profiles between segments breaks visual consistency — the outfit already changes every 3 episodes; the grade must not change with it. Pick the profile from the location/mood at episode planning, record it in the production log.

## Mood recipes (starting points for a custom grade)

Warm / inviting:
```
colorbalance=rs=0.06:gs=0.02:bs=-0.04:rh=0.05:gh=0.01:bh=-0.03,
eq=contrast=1.05:saturation=1.08:brightness=0.01
```

Cool / technical:
```
colorbalance=rs=-0.03:gs=-0.01:bs=0.06:rh=-0.02:gh=0.01:bh=0.04,
eq=contrast=1.06:saturation=0.95
```

High energy:
```
curves=all='0/0 0.15/0.08 0.5/0.52 0.85/0.92 1/1',
eq=contrast=1.15:saturation=1.2
```

Subdued / serious:
```
curves=all='0/0.04 0.25/0.22 0.5/0.47 0.75/0.73 1/0.94',
eq=contrast=1.03:saturation=0.75:brightness=-0.02
```

Change one parameter at a time (±0.05), then review a frame. Never push saturation above 1.2 on footage with people.

## Applying a LUT at reduced intensity

```bash
ffmpeg -i input.mp4 -vf "split[a][b];[b]lut3d='my_lut.cube'[graded];[a][graded]blend=all_mode=normal:all_opacity=0.7" output.mp4
```

Rules: correct before grading (normalize/white-balance first, creative LUT last); test on skin tones first — if people look orange, green or magenta, pull back; store LUTs in `assets/luts/` relative to the project.

## Skin-tone protection

Skin is the first thing viewers judge. On a vectorscope, healthy skin of any ethnicity falls on a narrow line at ~123°. If a grade pushes skin off that line, reduce saturation or adjust hue. After grading, check a frame with visible skin: `cinematic_warm` at 0.85 is pre-tuned to keep skin natural; `moody_dark` at 0.6–0.7 avoids grey skin.

## Workflow

1. Lock the edit first — grade the master, never a draft.
2. Pick the profile from the table; record it in the production log.
3. Grade one representative frame first (face + outfit + location in frame), review, then grade the full video.
4. Grade **after** any face enhancement, **before** final audio mix and upload.
5. Re-run the full-decode QC on the graded master (the grade must not introduce banding or clipping).
6. Burned-in captions go on after the grade; check contrast against the graded background (4.5:1 minimum, see `caption_craft`).

## Sources and credit

- Filter reference, chain order, profiles, mood recipes, LUT workflow, skin-tone line: adapted and reworded from `video-color-grading` in github.com/aicodedecode/awesome-muse-skills (`skills-imported/`), which itself adapts calesthio/OpenMontage under **AGPL-3.0** (see its LICENSE-NOTE.md). Internal use only — do not redistribute this file or its content in any published product or public repository without an AGPL-3.0 review.
- Dropped in adaptation: the upstream `color_grade` tool references (that tool does not exist here — grades are plain ffmpeg), the WCAG/colorblind-palette appendix (kept only as the 4.5:1 caption-contrast rule, which `caption_craft` owns), and the "generated visuals get a lighter grade" note (not applicable — our visuals are generated footage, graded like footage).
