---
name: ad-setup
description: Use when someone is starting with the Meta Ads Kit, has no AD-BRAIN.md yet, or their business, offer, client, voice or rules have changed. Triggers include "set up my ads", "onboard me", "set up my ad brain", "teach Claude my business" and "my ads don't sound like me".
---

# Ad setup

AI ads sound generic because the AI is guessing. This skill interviews the owner once and saves the answers in one file, `AD-BRAIN.md`, that every other skill in the kit reads first.

## Before the first question

1. Look for an existing `AD-BRAIN.md`. If there is one, update only what changed.
2. Ask for anything that saves typing: a website link, an old ad, a brochure, a recorded call, a voice note. Read it, draft the answers, and ask the owner to correct the draft. Correcting is faster than answering.
3. Tell them it's ten questions, one at a time, about 15 minutes, and they can say "skip" to anything.

## The interview

Ask these ten questions, one at a time, in this order. Don't write an ad until they're all answered or skipped. Talking beats typing, so suggest voice dictation. When an answer is vague, ask once for a real example, then move on. "Business owners" is vague. "A plumber with twelve staff, still doing quotes at nine o'clock at night" isn't.

| Question | Find out |
|---|---|
| 1. What do you sell, and what's a client worth? | What, where, how long. Gross profit per client, and the most they'd pay to win one, if they know. |
| 2. Who's your best client? | One real type of buyer, the moment they realise they need this, and who isn't a fit. Offer to add a second or third type at the end. |
| 3. What's stopping them? | What it costs them to leave it alone, what they've tried, what worries them, and the words they actually use. |
| 4. What's the offer? | The outcome, why they'd believe it, how soon, how little effort, price and conditions. |
| 5. What's the one next step? | The action after the ad, and what happens after the click. |
| 6. How do you talk? | Two or three real samples (a voice note or message is best, website copy is worst). Words they use and words they'd never say. |
| 7. What can you prove? | Every number, result, review or award they'd like to use: where it came from, its date, and whether they have permission. |
| 8. What can't you say? | Is the industry regulated? Who approves an ad before it runs? What have they been told not to say? |
| 9. How should it look? | Show the names in `references/looks.md` with one line each and recommend one. |
| 10. What can you film with, and where? | Camera, sound, light, places. |

For question 8, if the industry is regulated (health, finance, property, building, legal, credit, alcohol, gambling and others), name the regulator for their country, look up its current advertising rules if you can search, and save the link and the date checked. Say plainly that this is a starting list for whoever signs off, and not legal advice.

## Write AD-BRAIN.md

Copy the structure of `references/ad-brain-template.md` exactly. Fill it with the owner's words, not improved versions of them.

- An answer they didn't give is written as `[GAP: what's missing]`.
- A number with no source goes in the Proof table with **OK to use** set to `No, needs a source`.
- A client quote is checked against the industry's rules first. If the rules ban it, set it to `No, not allowed` with the rule. If they don't, and there's no permission yet, set it to `No, needs permission`.

Where to save it:

- **You can write to their folder** (Claude Code, or a connected folder): save `AD-BRAIN.md` in the folder they'll make ads in, and create an `ads/` folder beside it.
- **You can't** (a chat or a Project): give them the whole file to download and tell them to add it to the Project's files, so every new chat starts with it.

Other plugins from this kit read the same file and add their own section. Leave sections you don't recognise alone.

## Finish

Read back three things: the client, the offer in one sentence, and a two sentence sample in their voice. Ask "Does that sound like you?" Fix it until it does. If they gave you no sample of how they talk, ask for one voice note now. Then list the gaps that would cost marks later, worst first, and offer to write the first script with `ad-script`.

## Keep it alive

Whenever the owner corrects you, on any ad, add one dated line under **Learned rules** in `AD-BRAIN.md`: what went wrong, and the rule that stops it happening twice.
