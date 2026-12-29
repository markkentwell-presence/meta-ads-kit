---
name: ad-edit
description: Use when someone has footage for a Meta video ad and needs it cut, captioned, given a look, briefed to an editor or checked before upload. Triggers include "edit my ad", "brief my editor", "make an edit plan", "add captions" and "is this ready to upload".
---

# Ad edit

Read `AD-BRAIN.md` (the Look and Rules sections), and the best scored script. Then get a transcript of what was really said: make one or ask for one. People change words on camera, so run the spoken words through the two gates again before cutting.

Not filmed yet? Write the plan from the script, mark the times as estimates, and update it from the transcript later.

## 1. Write the edit plan

A table, one row per beat, that a person or a tool could follow without asking a question. Save it as `ads/<ad-name>/edit-plan.md`:

| Time | They say | We see | On-screen text | Sound |
|---|---|---|---|---|

Build it with these rules:

- The first frame is a face or the real thing, with the hook as text. No logo, no fade in.
- Cut gaps, repeats and false starts. Never join two sentences into something they didn't say.
- When they name something, show the real one: the shop, the product, the page, the person (with permission).
- Change something whenever attention would drift, roughly every three to five seconds. A tighter crop counts.
- One look from start to finish, from `AD-BRAIN.md`.
- The next step is spoken and on screen, and matches the button.
- Any number on screen carries its source or its condition, big enough to read.

## 2. Pick who cuts it

| Route | Good for | What to give them |
|---|---|---|
| **You, in any editor** | One or two ads | The table, plus the look as a preset |
| **An editor** | A batch | The table, the footage folder, the look row, one example ad they should match, and "ask before you change a word" |
| **Claude Code** | Lots of versions | ContentSkills, Sabrina Ramonov's free app: https://github.com/blotato/contentskills. It makes a storyboard you approve before it renders. |

If you can run commands and `ffmpeg` is installed, you can also do the basics yourself: trims, crops, captions and loudness. Work on copies. Never touch the raw files.

## 3. Hold it to the spec

- 9:16, 1080 by 1920, H.264 MP4.
- Captions two to four words at a time, high contrast, right to the letter.
- Keep words, faces and logos out of the top 14%, the bottom 35% and 6% of each side. If the ad carries a disclaimer or terms (a price condition counts), Meta says to keep the bottom 40% clear. Turn on the **Safe zone guardrail** in Ads Manager to check. https://www.facebook.com/business/help/980593475366490
- Even volume, with voice at about -14 LUFS, a common level for social video.
- Music only if it's licensed for ads. A song you can use in a normal post isn't automatically cleared for a paid one.

## 4. Check the finished file, not the project

Watch the exported file on a phone, start to finish:

1. Once on mute. Does it make sense?
2. Once with your eyes shut. Any gaps, clicks, clipped words or jumps in volume?
3. Once reading every word on screen out loud. Any typos, wrong numbers or missing conditions?

Then run `ad-score` on the finished edit. If you can't watch or hear the file, ask the owner for the answers.

## 5. Pack it up

- `ads/<ad-name>/final/<ad-name>_<hook>_<ending>_v<n>.mp4`, one per pairing
- The Meta copy from the script
- The score, the sources, and who signed off and when

Before spending: click the button yourself, check that the page has the same offer, price and conditions, and that somebody will answer the enquiry. What happens in Ads Manager is outside this kit.
