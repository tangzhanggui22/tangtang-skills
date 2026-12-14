# Stop Slop

## 适用边界（本地适配，2026-12-11）

- **只用于英文对外文本**：YouTube 英文标题/描述、博客英文稿、对外文案、发布说明。目的是去掉英文 AI 腔（套话开场、假对仗、被动语态、空泛断言）。
- **不机械套用**：歌词、标题里刻意的修辞（对仗、排比、押韵、夸张、口号式短句）是创作手段，不按本技能逐条砍；只在明显是 AI 套话时才动。中文短气泡本就口语化，不强套本技能。
- 与 youtube_packaging 分工：那边管标题/封面包装公式，这边管英文文风去 AI 腔；先包装、后过一遍 stop-slop 自评（35/50 门）。
- 纯 Markdown 规则，无代码、不联网、不碰凭据。

Eliminate predictable AI writing patterns from prose.

## Core Rules

1. **Cut filler phrases.** Remove throat-clearing openers, emphasis crutches, and all adverbs. See [references/phrases.md](references/phrases.md).

2. **Break formulaic structures.** Avoid binary contrasts, negative listings, dramatic fragmentation, rhetorical setups, false agency. See [references/structures.md](references/structures.md).

3. **Use active voice.** Every sentence needs a human subject doing something. No passive constructions. No inanimate objects performing human actions ("the complaint becomes a fix").

4. **Be specific.** No vague declaratives ("The reasons are structural"). Name the specific thing. No lazy extremes ("every," "always," "never") doing vague work.

5. **Put the reader in the room.** No narrator-from-a-distance voice. "You" beats "People." Specifics beat abstractions.

6. **Vary rhythm.** Mix sentence lengths. Two items beat three. End paragraphs differently. No em dashes.

7. **Trust readers.** State facts directly. Skip softening, justification, hand-holding.

8. **Cut quotables.** If it sounds like a pull-quote, rewrite it.

## Quick Checks

Before delivering prose:

- Any adverbs? Kill them.
- Any passive voice? Find the actor, make them the subject.
- Inanimate thing doing a human verb ("the decision emerges")? Name the person.
- Sentence starts with a Wh- word? Restructure it.
- Any "here's what/this/that" throat-clearing? Cut to the point.
- Any "not X, it's Y" contrasts? State Y directly.
- Three consecutive sentences match length? Break one.
- Paragraph ends with punchy one-liner? Vary it.
- Em-dash anywhere? Remove it.
- Vague declarative ("The implications are significant")? Name the specific implication.
- Narrator-from-a-distance ("Nobody designed this")? Put the reader in the scene.
- Meta-joiners ("The rest of this essay...")? Delete. Let the essay move.

## Scoring

Rate 1-10 on each dimension:

| Dimension | Question |
|-----------|----------|
| Directness | Statements or announcements? |
| Rhythm | Varied or metronomic? |
| Trust | Respects reader intelligence? |
| Authenticity | Sounds human? |
| Density | Anything cuttable? |

Below 35/50: revise.

## Examples

See [references/examples.md](references/examples.md) for before/after transformations.

## Source and license

Adapted 2026-12-11 from [hardikpandya/stop-slop](https://github.com/hardikpandya/stop-slop) by Hardik Pandya, MIT License. Full license text in `LICENSE` alongside this file; core rules and `references/` kept from upstream, local additions are the 适用边界 section above.
