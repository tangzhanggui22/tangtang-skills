# HTML5 Game Portal Submission

## Read the portal rules before packaging

- Read the portal's official developer docs and submission form requirements before building any package. Capture whether its SDK is mandatory, the exact init, loading and gameplay lifecycle calls, ZIP size limits, title and description length limits, thumbnail and icon size and format, and the categories and tags that actually exist.

- Check the terms that decide whether to submit at all before registering. Confirm exclusivity, revenue share, payout threshold and method, AI generated game policy, and whether partner distribution overlaps a portal the game is already on, so one game is not promised twice.

- Check what happens after submission before you submit. Learn whether a build can be replaced while review is pending, how many builds an account tier keeps, and what a rejection lets you change, because a known defect submitted anyway may be locked in until review resolves.

- Fit the listing copy to the portal before opening the console. Shorten titles to the cap, extend short descriptions to the minimum, pick fallbacks for missing categories and tags, and put the missing terms and any compliance note, such as virtual coins only with no real money play, in the moderator notes.

## Build one verified package per portal

- Build a separate ZIP per portal from the same game, each with only that portal SDK and ad breakpoints wired in, plus a plain build for storefronts that need no SDK. Never ship one portal SDK inside another portal package.

- Run each package locally before submission and watch the console. Confirm the SDK object exists, init succeeds, loading finished fires, and gameplay start and stop fire on real play, pause and game over, not only on menu screens.

- Treat a repeated QA warning as a defect, not a pass. When the portal inspector reports the same lifecycle warning on every game, fix the hooks and rebuild instead of manually overriding each one, and if a build with a known error is already in review, prepare the fixed build, record that it cannot swap in yet, and say so plainly.

- Assemble the whole submission kit before opening the console. For each game that means the portal ZIP, a thumbnail or icon in the required size, a cover image with a JPG fallback, and the fitted listing copy, so the flow never stalls mid form for a missing asset.

- Grant every file in the kit to the browser task that will upload it, thumbnails and icons included. A file mentioned in the assignment text but not granted cannot be uploaded, and the task will stop to ask for it.

## Run the console flow one game at a time

- Submit one game fully before starting the next, and verify each state change on the page. A file is uploaded when its filename appears in the upload list, not when a progress bar finishes, and a game is submitted only when the dashboard shows the review status.

- Upload the icon or thumbnail before filling text fields when an upload reloads the page, because unsaved description and tag fields can be cleared by the upload. Save the draft before retrying a failed upload so the retry attaches to the same draft instead of creating a duplicate.

- Stop retrying a granted file upload after it fails to attach twice with no site error. Switch to the user file pick handoff instead of repeating the same attempt, and check the page state before each retry so a file that did attach is not uploaded twice.

- Decide optional distribution switches from their stated terms, not by default. Enable a partner catalog only when non exclusivity and removal are stated, and leave switches with unstated terms off until they are verified.

## Hand file picks to the user cleanly

- Explain the extracted folder structure before the first pick. Say what the bundle contains, that each game has its own folder, and the exact path of the first file, so the user is not left guessing why the game they expect is not a single file.

- Keep the user bundle flat and pick friendly. Put each game portal ZIP and thumbnail at the top of its game folder with the portal name in the filename, rather than nested build folders the user must dig through under time pressure.

- Ask for one file per message with the exact path, the button to click, and what not to click yet, such as continue, create or save. Wait for the user to confirm the filename shows on the page before moving to the next file or game.

- When a replacement file is sent mid flow, say which earlier file it replaces and where it lands after download. A new cover format or fixed build arriving without that map reads as a second copy of the same thing.

## Track every submission to its outcome

- Keep a ledger with one row per game per portal. Record status, submission date, dashboard link or game id, build version submitted, QA warnings, and any fixed build waiting to replace it.

- Extend the recurring review check to every new submission the day it is made, not only the first game on the portal. A check that cannot reach the dashboard reports itself incomplete, never as no change.

- Reach a Google sign-in dashboard through the browser where the user is already signed in before asking them to type a password anywhere. When a saved login fails in the cloud browser, try the user's own paired browser next, and ask for a password takeover only when that route is unavailable or also fails. A public game page returning not found proves only that the game is not live, never whether it was rejected or is still in review.

- Report submitted, in review, approved and rejected as distinct states, and check the dashboard directly rather than relying on email alone. Tell the user the result when it changes and stay quiet when nothing changed, if that is the agreed cadence.

- Prepare a new portal package only as far as the user decision needs. Present the verified terms and the one registration step once, and let an unanswered offer rest instead of re-asking the same day with another package ready.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Submit the first game alone as a pilot when a portal is new, and only batch the rest after its SDK, asset and QA requirements are proven on a real submission.

- Keep a shared build script that rebuilds every portal package, thumbnail and listing from one source, so a fix lands in all portal builds at once instead of drifting between hand made ZIPs.
