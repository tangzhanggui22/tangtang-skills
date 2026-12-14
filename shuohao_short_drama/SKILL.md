# Shuohao Short-Drama Pipeline (local adaptation, 糖糖 2026-12-12)

Source: eternityspring/shuohao-skills, Apache-2.0 — audited 2026-12-12
(7,679 stars at audit; forwarded by niu via @Manorgw post).
Upstream LICENSE + NOTICE kept alongside this file.

## What was installed

Six zero-API sub-skills under `skills/`, pure local Node scripts
(no network calls in their scripts — verified by grep at audit):

- `skills/novel-outline/` — novel → adaptation outline
- `skills/novel-characters/` — character bibles
- `skills/novel-art/` — scene/prop art bibles (prompts only, no image gen)
- `skills/novel-script/` — screenplay
- `skills/novel-staging/` — staging/blocking
- `skills/novel-storyboard/` — storyboard + H3 production-pack export

Selftests verified at install: novel-outline 249/249, novel-storyboard
336/336 (`node skills/<name>/scripts/selftest.mjs`).

## Hard local rules (override upstream)

- Upstream `character-refs` was NOT installed: it generates images via
  paid OpenAI Images API or a ChatGPT/Codex subscription. Free-only rule —
  character reference images come from our own pipeline, never that script.
- Read the chosen sub-skill's SKILL.md fully before running it; resolve its
  relative references against its own folder.
- This pipeline complements, never replaces, `short_drama_preproduction`
  (asset locks, gates) and the 《糖糖和团团》 quality gate. Novel adaptation
  only from material we have rights to use; originals-first rule stands.
- Sponsor logos/links in upstream READMEs (APIMart etc.) are not endorsements
  and must not be followed into paid services.
