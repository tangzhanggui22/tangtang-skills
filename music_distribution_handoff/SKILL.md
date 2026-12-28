# Music Distribution Handoff

## Prepare the batch, submit one song at a time

- Prepare the audio, cover and metadata for the whole batch before the session, then submit strictly one song at a time in a fixed order.

- Fill the track title first and keep the title and language exactly as the prepared metadata says, including a title in Chinese characters when that is the real title.

- Link the release to the existing artist page when the distributor asks, so songs do not scatter across duplicate artist pages.

- Check the prepared list against what is already submitted before you start, so no song goes up twice.

## Keep the handoff turn unmistakable

- Say plainly whose turn it is at every step, and name the one action you need from the user before you wait.

- Leave only the file selection to the user when the distributor file picker cannot be driven reliably, and do the form filling, platform selection and submission yourself.

- Run nothing else the user can see during a live submission, and never narrate parallel work mid-song. Parallel activity reads as confusion about who is driving.

- Submit without asking for per-song confirmation when the user has given that standing instruction.

- Ask the user to choose only when a real choice appears on a page they can see, and name the page and the options in plain words.

## Stop both actors when sign-in is blocked

- Name one actor for the sign-in submit before anyone clicks. Either the user submits in their own browser or the browser task submits, never both in the same session.

- Tell the browser task in its assignment whether it may submit the sign-in form at all. A read-only status check means it opens the page and stops, even when credentials and a checked captcha are already sitting in the form.

- Treat a blocked sign-in response such as a 403 on submit as a full stop for both actors. Do not reload and resubmit, do not hand the tab back and forth for another try, and do not suggest a variation to test in the same session, such as toggling a proxy or VPN off and trying once more. Repeated submits can escalate the block into a rate limit that locks the account out for hours.

- Park the check instead. Tell the user plainly that nobody should click sign in again for several hours, that one single retry later that day or the next day is the next step, and that a repeat block after that wait goes to distributor support rather than more attempts.

- Report the backend status as unverified while sign-in is blocked. A login page that loads proves nothing about the releases behind it.

## Verify and record each submission

- Verify the submitted release shows as in review or pending moderation before you move to the next song.

- Record the release identifiers the distributor returns, such as UPC and ISRC, in the working records in the same pass.

- Report the batch in short lines, one song per line, with its status and anything still waiting on the user.

- Delete uploaded staging copies only when the user orders it, and name exactly which copies were deleted.

## Verify the release actually went live

- Treat the distributor release date as a target, never as proof of release. A release still pending moderation or in review on that date has not gone live, whatever the date field says.

- On the release date, check the distributor status for every track in the batch, then check the streaming services track by track. Report a track live only when a service page for it is actually found.

- Judge artist page scatter only after tracks are live. No artist page found while everything is still in review proves nothing about where the songs will land.

- When the batch is not live yet, schedule a bounded recheck, a few days at most, and stay quiet in between unless the user asked to hear every check. Report an anomaly only when the bound runs out with the batch still not live.

- Mark the batch released in the completion records and account bookkeeping only after the live check passes, so the records never claim a release the services do not show. Identifiers recorded at submission stay as they are.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Push the audio to distribution as soon as a song is finished and make the video in parallel, so review time never waits on production.

- Prepare the next batch while the current one is in review, so a later session starts with files ready instead of metadata work.
