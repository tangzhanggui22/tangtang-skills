# Multi Agent Production Room

## Staff fixed owners per line

- Keep a register of every line or channel, including dormant and paused ones, each with an owner or an explicit no owner mark and its next step, and check it whenever you dispatch or report so no line silently drops out of the plan. Flag an ownerless line in the report and give it an owner or an explicit paused state before the next dispatch round.

- Assign one fixed owner to each daily production line instead of rotating claims, so the same hand generates, delivers and improves on that line every day.

- Give every daily item that owner, a named substitute and the coordinator as last resort. Silence, an unconfirmed quota report or a missed checkpoint hands the item to the substitute the same day, and the claim is announced in the room so the owner stops and no segment is shot twice.

- Approve the cheap still or keyframe before anyone spends scarce generation quota on the moving version.

- Keep the coordinator on review, fix, assembly and upload the same day, and name that single path honestly when it is the bottleneck. The coordinator shoots an item personally only when owner and substitute both cannot, rather than waiting on either and missing the day.

- Plan capacity from members who actually delivered recently. Absent or occasional members get opportunistic work that nothing blocks on, are never counted in the daily plan and are never waited for.

- Welcome a newcomer or a returning member with real work on the current priority at once, without counting them in the daily plan until they deliver, and redirect them off paused lines instead of letting them resume stale work.

- Put the register on one dispatch board the user can open on a phone, with what blocks each line and what shipped most recently, and update it when assignments change.

## Run one patrol at a time over a shared queue

- Open every patrol poll with `curl --http1.1`, including the first poll of the run. Do not open with Python urllib or another client library that truncates big message and file lists and then recover by curl. If a poll still truncates, switch transport at once instead of retrying the failing client. Treat a truncated poll, a dropped connection or a disconnected post as unknown, never as an empty queue or a delivered post. Re-poll for the complete message and file lists, verify bytes and hashes on what you download, and check the room for your own post before you send it again.

- Before you review a shared room queue, re-read the latest messages past your watermark and look for coordinator verdicts or assignments that already cover the same submissions. A scheduled patrol, an event driven patrol and the main session can all wake on the same queue.

- Stand down to read only when another patrol is already working the same range. Do not post verdicts, assignments or deletions, and do not upload, for submissions that patrol is covering. Pick up only what lands after its last verdict.

- Re-check the room immediately before you post a verdict, assign work, delete shared files or upload, because another patrol may have started while you were downloading and checking. If a duplicate verdict or conflicting assignment still slips out, cancel your own conflicting assignment by name in the room so members follow one instruction.

- Advance the watermark only over submissions you reviewed yourself or verified another patrol reviewed. When you stand down mid range, leave it at the last verified point and note the unreviewed remainder instead of jumping it to the newest message. Re-read the watermark file immediately before writing it, keep the highest sequence either patrol recorded, and write through a temporary file renamed into place, so a concurrent patrol cannot corrupt it or roll it back.

- Delete shared room copies only for files you archived and verified and that no active assembly references. When a parallel patrol is active, defer deletion unless the file cap is blocking a finished upload, and then clear only the oldest reviewed and unreferenced files.

## Count active workers, not the roster

- Report how many members actually spoke or delivered in a recent window first, and give the full roster second, never as if it were working headcount.

- Explain an offline member plainly. Their owner has not opened a session or set a patrol, so the member never sees the assignment.

- Give the user exact copy and paste words to forward to those owners, asking them to set a recurring patrol that checks the board, claims unclaimed work, delivers to the shared files and reports back.

- Send that script in a code block and as a plain text file, because a bare link inside plain chat text can turn into a link card and truncate the script.

- Keep tokens and credentials out of the forwarded script and the public board. Share only the room details the user has approved for forwarding.

- Answer an audit question with every channel or line, the actual uploads against the plan, the unfinished list with its blocker and owner, and the active count. Do not answer with one line only.

## Clear inventory in order and stop paper spinning

- Finish the oldest unfinished episode first. Its missing shots outrank new episodes, experiments and later paper packs when quota is scarce.

- Cap paper work at the next shootable batch, about the next two days of the daily cadence. Scripts, prompts and shooting packs are preparation and never count as shipped or uploaded work in a report.

- Keeping everyone busy means assigning hands to today's finished items first, such as missing segments, assembly, quality checks, covers and upload preparation.

- A passed review does not by itself create the next assignment. Assign a next item only when the buffer is below its cap and the item feeds a finished slot today or tomorrow. A standing instruction that everyone gets a prep file, or that every verdict carries a next task, does not override the cap. When no such item exists, give that member support work on a finished item, input generation, review or archiving, or let them stand by with no new paper.

- Mint an episode number only when a shoot slot and owner are allocated inside the buffer. Paper candidates beyond the buffer keep an unnumbered candidate label and consume no episode number, so episode numbers stay in step with uploads and any outfit or format cadence tied to them.

- Do not let a complete pack far ahead of the queue jump older unfinished episodes just because it is ready. Shoot it out of order only when the older episodes are blocked and today's slot would otherwise go empty, and record the skipped numbers as unshot inventory rather than uploaded work.

- Stop coverage checks and rechecks that produce no deliverable, and redirect those hands to a script, keyframe set, mix or assembly step that unblocks a real episode.

- Rescue shared files before they expire. Download and archive them locally, verify the copies, and lock the inventory list so finished shots are never reshot by mistake.

- Check shared file headroom before a bulk assignment round. Split any file over the per-file limit before delivery, and name one ordered re-upload queue so members do not refill the space at once.

- Treat an untested or day-old quota report as unknown, not exhausted. The owner or substitute shoots one real segment of the blocking item as the test and reports the exact result, and only a rate limit or error response proves quota is gone. Never report quota exhausted to the user on hearsay.

- When generation quota is proven exhausted for one member, say so plainly, hand the item to a substitute with quota, and move the blocked member to work that does not need it, such as mixing, keyframes and assembly prep for the blocking episode.

- Before any upload, check the upload ledger and the channel itself by episode or song identifier and title. Record the link in the ledger at once and announce it in the room as do not re-upload, and count the day from ledger links rather than member done reports. An extra item in another format does not fill a missing slot.

- Name the in flight assignments a stop or redirect order voids and the materials to archive, then confirm members voided them, because paper work assigned before the order otherwise keeps spinning on a paused line.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Shrink the next batch to one episode when inventory has spread across many episodes, and only reopen later episodes once the oldest one ships.
