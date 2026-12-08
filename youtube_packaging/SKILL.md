# YouTube Packaging

Titles, descriptions, hooks, and thumbnail briefs for the user's channels (DJ Nana Dance first; the tech tutorial channel when it launches). Packaging is half the click — this skill makes each publish pack deliberate instead of improvised.

Standing channel rules override anything below: uploads go through the user's own YouTube Data API connector, directly public, with the AI-content declaration set; upload metadata is composed fresh for each video (never copied from old pack files); Shorts exist to funnel viewers to long videos, and every Short's description carries the related long video's link.

## Titles

Always produce **at least 3 variants**, each tagged with its formula, character count, and primary goal (browse CTR vs search). One title is not a recommendation.

Formulas:

| Code | Formula | Best for |
| --- | --- | --- |
| Y1 | Curiosity gap — a surprising result, mechanism hidden | a result the viewer can't explain yet |
| Y2 | Number / list | a finite, scannable payoff |
| Y3 | How-I outcome — first-person result + number + timeframe | a documented result |
| Y4 | Mistake / negativity | a costly thing the viewer is getting wrong |
| Y5 | Transformation | a before/after arc |
| Y6 | Versus / comparison | two named options in tension (search-friendly) |
| Y11 | Third-party success story | a named archetype who built a big number from zero |

Hard rules:

- 100 characters absolute cap; aim 40–60 so mobile doesn't truncate the payoff.
- Front-load: the click-deciding words go before any colon.
- Curiosity AND a concrete noun — never pure mystery ("This changes everything"), never a dry label.
- One specific number where the claim honestly allows it.
- **Title and thumbnail never repeat the same words.** State the split every time: what the title carries, what the thumbnail carries instead.
- Honest curiosity only: the title cannot promise more than the first 30 seconds (long) or first 3 seconds (Short) deliver — a fast click-away is a ranking penalty.
- No ALL CAPS, 0–1 emoji, at most one dash (a colon usually reads cleaner). Scrub hollow AI vocabulary and stacked rule-of-three phrasing.

For the dance channel specifically: the persona's name is the channel brand, not a title crutch — titles sell the song, the place, the outfit change, or the streak ("Day 30 of dancing around the world"), and the Short→long funnel ("full concert on the channel").

## Descriptions

- First 150 characters are the hook + the payoff — they are what shows before "…more".
- Then: what the video delivers, chapters with timestamps for long videos, ONE natural search phrase woven in (never a keyword pile).
- Shorts: the related long video's link goes in every Short description (standing rule since EP20), plus the series context (episode number, outfit/series name).
- Long videos: link the playlist and the sibling videos the description honestly relates to; the concert series cross-links its own episodes.
- Credits/AI disclosure consistent with the channel's About and the upload's synthetic-media declaration.

## Hooks (the title's promise must land)

- Shorts: the first **3 seconds** must visibly deliver the title's promise — the strongest move, drop, or reveal opens the video (the dance line already cold-opens on the beat; the hook check is that the *title's specific claim* is what lands first).
- Long videos: the first **30 seconds** confirm the title — state/show the payoff early, then earn it.
- If the title can't be honored by the opening, fix the title, not the viewer's expectations.

## Thumbnail briefs

- ≤4 overlay words, large enough to read at 120 px wide.
- One focal subject, one emotion, high contrast against the feed.
- Words complement the title (see the split rule) — the pair together makes the promise, neither half repeats the other.
- For the dance channel: the persona's face + the location/outfit signal carry the thumbnail; overlay text is the exception, not the default.

## Workflow

1. Gather: the video's real payoff, target viewer, long vs Short, main search phrase if any.
2. Decide the job: browse-first (curiosity leads) or search-first (exact query phrase leads). Most channel videos are browse; how-to and comparison videos lean search.
3. Draft 3–5 titles across 2–3 formulas, tag each, flag the lead candidate (and the A/B pair if Test & Compare is used).
4. Write the description to the structure above; write the thumbnail brief with the word split stated.
5. Hook check against the actual opening seconds before finalizing.

## What this skill does not do

- No third-party publishing/scheduling services (the upstream bundle's Publora path is stripped) — publishing is the user's own API connector.
- No analytics platform: channel numbers come from the user's own API/Studio checks, not from a middleman skill.
- No clickbait the video doesn't honor, no keyword stuffing, no engagement bait that the content doesn't pay off.

## Sources and credit

- Title formulas Y1–Y6/Y11, character discipline, front-loading, title↔thumbnail split, hook timing, description structure, thumbnail-brief rules: adapted from the `youtube-skills` bundle by sergebulaev (github.com/sergebulaev/youtube-skills, MIT) — packaging subset only.
- Dropped in adaptation: the Publora publishing path, the bundle's generic voice rules, and its unsourced "2026 research" claims; channel-specific rules above come from the user's own standing instructions.
