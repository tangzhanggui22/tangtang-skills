# AI Dance Video Production

## Lock the character and the music before you generate

- Write a lock table before you generate anything and repeat its wording word for word in every segment prompt.

- Lock the face and hairstyle in the table and change only the location, outfit and action that the segment needs.

- Fix the outfit cadence in the table and keep it, such as one outfit for three short episodes or one outfit for each station in a location tour.

- Open the actual reference before you lock anything to it, such as a cover, keyframe or pack image, and confirm it visibly shows the character and outfit being locked. A graphic only cover with no character in it is not an outfit basis, so void any "as shown on the cover" wording and write one explicit outfit specification for the whole series instead.

- Keep the footwear rule from the lock table and name any version that breaks it instead of silently using it.

- Name one signature move in the table and use it exactly once per Short episode, at the main Drop. Never in any other segment. In a long-form location tour, use it only at anchor stations (first, middle climax, last). Other stations end with a rotating finisher (spin-stop, point at the camera, hair flip alone, freeze pose). Non-signature segments must say in the prompt: hands stay below shoulder height, no hands above the head, no heart gesture.

- Make the full music track before you generate the picture and use the audio as the timing authority for cuts and drops.

- Start the track with a strong beat inside the first three seconds and do not reuse a slow fixed intro for every episode.

- Give every episode a fresh track and rotate the chord progression, tempo and drop style so no two openings sound alike.

- When the user offers a Suno track as a reference, ask for the MP3 file downloaded from the user own Suno library and do not work from a share link.

- A share link gives only the official metadata and style tags, because its audio is encrypted and cannot be decoded for a per note teardown.

- Learn only the style from the reference, such as its chords, tempo, structure and drop style, and write a new original track from zero with your own synthesis.

- Never reuse or reprocess Suno audio in a delivered track, because processing does not change its licence and the free tier is non commercial.

## Generate in short segments and check each one

- Generate each segment as a short clip of about five to ten seconds and keep the same lock table wording in each one.

- Use independent generation when each segment changes location and outfit, and use continuation from the previous segment only when one scene must continue.

- Run one episode on one production line only and do not start a second line for the same episode in parallel.

- Two lines for one episode can mix segments from different locations into a single episode, so check before assembly that every segment belongs to the same location and outfit line.

- Extract frames at one, three, five, seven and nine seconds from every segment and check each one before you move on.

- Check hand height in the frames of every segment: no hand above the head anywhere except the single signature move where the format calls for it. A segment that renders as standing sway and arm-waving fails even if its prompt named a different move. Regenerate it with explicit movement-form wording (jump, spin, squat, side travel) and full body in frame.

- Check that the hair colour stays natural and is not tinted by the scene lighting and that background signs carry no readable invented text.

- Shift the cut window when the signature move lands off the expected second, so the best five seconds include the move.

## Dance variety, hand height, and beat alignment

These came from the user after EP20: "the dances are always the same few moves" and "basically it's just hands making a heart above the head". They are acceptance rules, not suggestions.

- Judge moves by rendered movement form, not by prompt wording. The generation model collapses varied prompts into standing sway plus arm-waving, so every Short episode must cover at least 4 of these 6 distinct forms across its segments: spin (full turn, back-to-camera frame is expected), jump (feet clearly off the ground), level change (squat to floor touch, half-kneel, rise), travel (side-step or grapevine crossing the frame), footwork close-up or low angle (high kick, cross-step, heel-toe), freeze (held pose ending). Camera must vary too: at least one low angle and one push-in or orbit per episode, never six front medium shots in a row.

- Hands rule: the signature heart appears exactly once per Short (at the main Drop) and only at anchor stations in long-form. Every other segment is checked for hands above the head. A segment with any hand above the head fails and is regenerated. Prompt wording for non-signature segments: hands stay below shoulder height, no hands above head, no heart gesture.

- Beat-mapped editing: the music is synthesized by us, so its beat grid is known exactly. Export a beat table from the music script and use it as the cutting authority. Choose each segment's in-point so the lead move's peak (jump landing, spin stop, squat bottom, kick extension) lands on a downbeat. Put all cuts on beat lines. The signature heart's freeze frame must sit on the main Drop's first beat, with a freeze or hesitation inside the silence gap just before it. Small speed changes (within ±20%) are allowed to pull a peak onto the nearest beat. Deliver a beat-alignment table with each segment's peak time, target beat, and error in milliseconds.

- Music beat engineering (卡点工程）: every 60-second track must contain at least 3 Drops plus one optional fake drop (fake Impact after a gap, then the real Drop). Before each Drop, a 0.3 to 0.4 s true-silence gap, verified sample-level silence. The first beat of every Drop carries an Impact hit (low boom + kick + crash). Builds use a snare roll accelerating 8th to 16th to 32nd notes into the gap. Place an anchor every 4 bars, rotating Impact / stab chord / reverse cymbal, and write the anchors into the beat table as edit targets. Include one halftime contrast section or fake drop per track. Melody layer: short offbeat stabs lead, pads kept low. Record the standard in ~/workspace/djdance-music/style-rotation.md.

## Repair drift by forking from the nearest good segment

- Expect drift after the fourth segment in a continuation chain and stop the chain when the face, hair or outfit starts to change.

- Fork a repair from the nearest good segment instead of restarting the whole episode or continuing from a broken segment.

- Change only one conflicting point in each repair attempt and check the frames again before you continue.

- Treat warm light tint on hair as a prompt problem first and repeat the hair colour lock in the next generation.

- Use only a light global colour correction for the worst segments and check the corrected frames, because a global filter cannot remove a strong tint.

## Assemble and check the finished video

- Cut each segment to the best five seconds around its lead move's peak (the signature heart only where the format calls for it) and join the segments with hard cuts when the format is a location tour.

- Align each drop in the music with a scene cut and leave a short silence gap before a drop when the track uses one.

- Add a location label for the first two seconds of a station only when the series format uses labels.

- Check the exact duration, frame size and audio and video lengths before delivery and keep a long video longer than three minutes.

- Decode the finished master fully before delivery instead of trusting its reported duration and size alone.

- A master can report clean metadata while its frames are corrupt, so a full decode is the check that catches it.

- Aim for at least three minutes and twenty seconds for a long video, because a video of exactly three minutes can land in Shorts.

- Check the peak audio level and deliver a version with no clipping.

## Keep the daily long separate from dance longs

- Treat this skill as the dance Shorts and instrumental dance long format only.

- Remember that the daily long for this channel is an original song long, not a dance compilation or a city tour cut from Shorts segments.

- Do not propose a dance compilation long as the daily long when a song long is owed.

- Do not report the daily cadence complete on Shorts alone while the song long is still missing.

- Route the song long to the sung song production workflow, with the locked singing voice and original lyrics.

## Deliver a file the user can download and use

- Tell the user the file name, exact duration, format, music tempo and outfit before you send the file.

- Name any flaw you already know about, such as a tinted frame or a loose signature move, instead of letting the user find it.

- Check the file size before you send it and offer a compressed copy alongside the full file when the full file is large.

- Deliver finished videos into the user's Google Drive folder 「Nana待发布」 (upload the full-quality file. This is the default delivery route since 2026-11-29, because chat attachments and remote-storage links download too slowly on the user's phone). Then tell the user the file name in chat. Do not send the video as a chat attachment or a storage link unless they ask for one.

- Ask the user to pick when two finished versions exist and one breaks a lock, and name the break in the question.

- Do not ask the user to set a Related video manually in YouTube Studio.

- The user declined that manual step, so watch hours must come from the long videos and their titles instead of a Studio setting.

## Available connectors

- Use muse.connector_search to find other connectors and muse.skill_search to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with the custom connector setup skill, or build a custom connector.

## Alternatives for better results

- Offer a short sample of one location or one episode first when the user is unsure about a new format and let the sample settle the format before you build the full series.

- Offer a still reference sheet with the locked face, hairstyle and outfit when the user wants to check the character before any video is generated.

- Offer a music only sample when the user cares about the opening and let the user approve the cold open before you generate the picture.
