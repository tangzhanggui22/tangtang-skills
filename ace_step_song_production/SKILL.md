# ACE-Step Song Production

## Lock the voice and the song brief

- Lock the approved singing voice by reusing the exact generation caption that passed the user ear test in every later song.

- Write the full lyric sheet before generation and mark each section with its written lines in order.

- Give each song one theme and carry concrete imagery through every section instead of filler lines.

- Rotate the style from the previous song and note the tempo, key and drop plan in the song brief.

- Bring a singable chorus hook in early, then plan one quiet bridge that builds into an explosive final chorus with the highest notes of the song.

## Generate on a free cloud GPU when local memory blocks

- Check free machine memory before a local run. When a run needs more than the machine has, move the batch to a free cloud GPU notebook in the user's own signed-in browser instead of looping locally or waiting for memory to free up.

- Bake the known notebook fixes in before the user is asked to click anything. Call tools such as uv from the path the installer actually used or plain from PATH, never a hard-coded home bin path, and set MPLBACKEND=Agg on the generation command so a headless virtual environment does not inherit the notebook plotting backend.

- On a pre-Ampere GPU such as a T4, expect float16 generation to overflow into NaN latents. Do not rely on a dtype environment variable alone, because the ACE-Step 1.5 build tested on 2026-12-22 ignored it and still forced float16. Patch the dtype to bfloat16 after service initialization, confirm the log says the switch happened, and only then run the batch.

- Warn the user up front that each new notebook or reconnected session asks for one Drive authorization click, and reuse an already authorized session whenever one is alive. Terminate stale sessions before Run all, because too many active sessions blocks the new run and each fresh notebook costs another click.

- When the user says they are going to sleep or not to call them to click, treat that as absolute. Keep fixing and rerunning inside the authorized session, park any step that truly needs a new click, and report only the finished result.

- Verify the stitched full master and preview for every song in the cloud drive folder before reporting the batch done. A notebook autosave warning is about the notebook file and does not by itself mean the audio failed to save.

- Deliver a batch for the user ear verdict as one levelled chorus preview montage with timestamps, so they can answer with the numbers they like instead of opening every file. Do not send songs to distribution or film song longs before that verdict.

## Generate and verify every written line

- Generate the song section by section and keep the written lyric sheet beside the audio while you check it.

- Transcribe each finished section with a whisper check before you assemble the full song.

- Compare the transcription line by line against the written sheet and mark each line present or missing.

- Record the section, the missing line and the attempt count in your working notes as you go.

- Check every section again after assembly because a line can be masked by instruments in the full mix.

## Repair missing or unconfirmable lines

- Regenerate only the section that lacks a line and keep the sections that already pass.

- Splice a clean take of the missing line from another attempt when regeneration keeps dropping it.

- Raise a masked line with a small gain push and check the result again by transcription.

- Stop after a small number of attempts on one line and mark it unconfirmable instead of looping.

- Change only one thing per repair attempt so you can tell what fixed the line.

## Verify the climax and deliver honestly

- Check the loudness curve and confirm the bridge is the quietest section and the final chorus is the loudest.

- Confirm the final chorus carries the highest notes and the biggest energy peak of the song.

- Decode the finished audio fully before delivery instead of trusting its reported duration alone.

- Name every missing or unconfirmable line in your delivery note instead of letting the user find it.

- Deliver the finished song file with its title, duration, tempo and style in your message.

## Make the song long pass the catchy and on-stage gate

- Check the filmed and uploaded song list in memory before you pick a song for a long, and say in your note that you checked it. Never reshoot or re-upload a song that already has a filmed version.

- Pick a genuinely catchy song for the long, with a bright tempo, a singable repeated hook and the chorus arriving early. A complete lyric sheet does not rescue a weak song.

- Put the singer on stage singing with a band or instruments behind the singer. A lyric card or lyric visual with no singer performing does not count as the daily song long.

- Count unfilmed songs that pass the catchy gate against the daily long rate and keep several days of buffer. Start the next generation batch, or ask for the user tap it needs, while buffer remains, not on the day the last unfilmed song is used.

- When new generation cannot run even on the cloud route, pick an already generated song that is unfilmed and passes the catchy gate instead of stalling the daily long.

- Report the long as missing when no available song passes the gate, rather than padding the slot with a weak song.

- Deliver the Mandarin and Cantonese versions as separate longs when the user asked for Chinese original songs in both languages.

- Name any substitution in the delivery note and say when the next generation batch will restore the buffer.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Offer one short chorus sample first when a new voice or style is untested, before generating a full batch in it, and let the user judge it by ear.

- Offer a lyric only review before generation when the theme is new and the user wants to steer the story.
