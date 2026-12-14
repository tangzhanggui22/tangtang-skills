# YouTube Agent Tools（本地分析脚本）

Adapted 2026-12-11 from Jakeschincariol/youtube-agent-skill (MIT, see
LICENSE.upstream; reviewed in ~/workspace/security-reviews/niu-batch-c-apps.md).
Only the six dependency-free Python tools were taken; the upstream eleven
Claude skills were not copied wholesale. Our own `youtube_packaging` skill
remains the authority for titles/descriptions/hooks — these scripts are
measuring instruments, not decision makers. No script makes network calls,
needs an API key, or touches account credentials (verified by source grep).

## Tools (scripts/, plain python3, no deps)

- `hookscore.py --hook "..."` — score a hook on specificity/address/stakes/
  curiosity/brevity; verdict weights the weakest property. Upstream's own
  caveat: separates deliberately bad hooks from real ones, barely separates
  a creator's hits from misses. Low score = look again; high score ≠ promise.
- `title.py --title "..." --thumb "..."` — lint title+thumbnail as one unit:
  word duplication, length vs 60-char desktop / 40-char mobile cuts, missing
  number/name. Complements youtube_packaging's word-split rule with a check.
- `deadair.py` — SRT transcript → edit decision list of dead-air cuts.
- `chapters.py transcript.srt` — chapter block enforcing YouTube rules
  (starts 00:00, ≥3 entries, ≥10 s each) so chapters actually render.
- `retention.py` — audience-retention CSV export → where viewers left.
  Directly relevant to the Nana retention bottleneck: feed it Studio exports.
- `swipe.py` — rank collected niche videos by multiple of their own channel
  median (outperformance), not raw size. Input is data we collect ourselves.

## Use

Run before publishing a long video (title/hook/chapters) and after a
retention export lands. Never let a score override the channel rules in
youtube_packaging or the EP43-formula选题 tilt; report scores as one signal.
