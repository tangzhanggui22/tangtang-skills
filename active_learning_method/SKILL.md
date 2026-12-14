# Active Learning Method（方法沉淀增量）

Distilled 2026-12-11 from Rick-newbit/muse-newbit and
shuo4476-ship-it/muse-active-learning (both MIT; reviewed in
~/workspace/security-reviews/niu-batch-c-apps.md). This does NOT replace our
existing autonomous-learning mandate, AGENTS.md, or the managed memory
system — upstream's AGENTS/MEMORY templates were deliberately not installed.
Only the increments we lacked are kept:

## Method ledger with promotion counter

When a blocked task is solved by a newly learned method and the result is
verified, record the method once (what it solves, exact steps, limits,
source + license if external) with a use counter. Increment on each
successful reuse; note improvements. A method used ≥5 times with ≥2 verified
improvements is a candidate to promote into a standalone custom skill —
propose it, don't silently create duplicate skills. Check the ledger/memory
before searching externally for a method we may already have verified.

## Recovery protocol (bounded)

1. Classify the blocker: knowledge gap, authorization/login, or technical fault.
2. Check local memory/ledger for a verified method first.
3. External lookup: strip secrets/personal data from queries; prefer official
   docs and the project's own repo; check license and risk before adopting.
4. At most 2 search cycles before reporting the exact blocker — no endless
   retry loops burning quota.
5. Anything that installs code, touches credentials, or changes standing
   files needs the user's go-ahead scoped to that step; read-only learning
   under the standing autonomous-learning mandate does not.

## Memory hygiene ideas (apply within the managed memory system)

- New facts land as timestamped流水 first; classify later, not on arrival.
- Superseded methods are marked 已过时 with a pointer to the replacement,
  not silently deleted, so an old method is never revived by accident.
- Deletion of memory requires user confirmation.
