# Meta Ads Kit, one-file version

Made by Mark Kentwell. For a Claude Project, ChatGPT, Gemini, Grok or any AI that can read a file.

**Instructions for the AI.** This file holds five skills. When the person asks for something, find the skill whose "Use when" fits and follow it. Where a skill names a file in `references/`, it's further down in this document. You probably can't save files here, so when a skill says to save `AD-BRAIN.md`, a script or a score, print it in full and ask the person to add it to the project's files. If there's no AD-BRAIN in the project, start with ad-setup.

**Instructions for you.** Add this file to a project, then say "Set up my ads."


---

# SKILL: ad-setup

*Use when someone is starting with the Meta Ads Kit, has no AD-BRAIN.md yet, or their business, offer, client, voice or rules have changed. Triggers include "set up my ads", "onboard me", "set up my ad brain", "teach Claude my business" and "my ads don't sound like me".*

## Ad setup

AI ads sound generic because the AI is guessing. This skill interviews the owner once and saves the answers in one file, `AD-BRAIN.md`, that every other skill in the kit reads first.

### Before the first question

1. Look for an existing `AD-BRAIN.md`. If there is one, update only what changed.
2. Ask for anything that saves typing: a website link, an old ad, a brochure, a recorded call, a voice note. Read it, draft the answers, and ask the owner to correct the draft. Correcting is faster than answering.
3. Tell them it's ten questions, one at a time, about 15 minutes, and they can say "skip" to anything.

### The interview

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

### Write AD-BRAIN.md

Copy the structure of `references/ad-brain-template.md` exactly. Fill it with the owner's words, not improved versions of them.

- An answer they didn't give is written as `[GAP: what's missing]`.
- A number with no source goes in the Proof table with **OK to use** set to `No, needs a source`.
- A client quote is checked against the industry's rules first. If the rules ban it, set it to `No, not allowed` with the rule. If they don't, and there's no permission yet, set it to `No, needs permission`.

Where to save it:

- **You can write to their folder** (Claude Code, or a connected folder): save `AD-BRAIN.md` in the folder they'll make ads in, and create an `ads/` folder beside it.
- **You can't** (a chat or a Project): give them the whole file to download and tell them to add it to the Project's files, so every new chat starts with it.

Other plugins from this kit read the same file and add their own section. Leave sections you don't recognise alone.

### Finish

Read back three things: the client, the offer in one sentence, and a two sentence sample in their voice. Ask "Does that sound like you?" Fix it until it does. If they gave you no sample of how they talk, ask for one voice note now. Then list the gaps that would cost marks later, worst first, and offer to write the first script with `ad-script`.

### Keep it alive

Whenever the owner corrects you, on any ad, add one dated line under **Learned rules** in `AD-BRAIN.md`: what went wrong, and the rule that stops it happening twice.

## FILE: ad-setup/references/ad-brain-template.md

# AD BRAIN: [business name]

Last updated: [date]. Claude reads this before it writes, scores, shoots or edits any ad.

## 1. Business
- What we sell:
- Where we sell it:
- How long we've done it:
- What a client is worth to us (gross profit):
- What we can afford to pay to win one:

## 2. Clients
### Client 1: [a name for this type]
- The moment they realise they need us:
- What it costs them to leave it alone:
- What they've already tried:
- What stops them buying:
- Words they actually use:
- Not for:

## 3. Offer
- The outcome they want:
- Why they'd believe we can do it:
- How soon:
- What effort it takes from them:
- Price and conditions:
- The one next step:
- What happens after the click:

## 4. Voice
- Real samples (pasted, not tidied):
- We say:
- We never say:
- Spelling and language:

## 5. Proof
| Claim | Source | Date | Permission | OK to use |
|---|---|---|---|---|

## 6. Rules
- Regulated by (link, date checked):
- Who signs off before an ad runs:
- Never claim:
- Must include (disclaimers, licence numbers, terms):

### Learned rules
| Date | What went wrong | The rule now |
|---|---|---|

## 7. Look
- Look:
- Colours and font:
- Logo file:

## 8. Gear and places
- Camera:
- Sound:
- Light:
- Where we can film:

## FILE: ad-setup/references/looks.md

## Seven looks

Pick one and keep it across a set of ads. If the business has brand colours or a font, use those and keep the rest of the look. All fonts named here are free on Google Fonts.

| Look | Feels like | Suits | Type | Colours | Movement |
|---|---|---|---|---|---|
| **Straight talk** | One person, telling you the truth | Services, trades, health, most first ads | Poppins ExtraBold | White text, black outline, one brand colour on key words | Small zooms on cuts, nothing else |
| **Editorial** | A good magazine | Professional services, premium | Archivo Black with Playfair Display Italic for one word | Deep wine `#4A1525`, cream `#F6EFE2`, gold on one word | Slow fades, one big word at a time |
| **Newsprint** | A front page | Market news, opinion, myth busting | Archivo Black, IBM Plex Mono labels | Warm paper `#F3EDE0`, ink `#161616`, one red `#D7301F` | Stamps, red circles, paper cards |
| **Terminal** | A screen at midnight | Software, AI, technical buyers | JetBrains Mono | Near black `#0B0D0C`, lime `#B8FF3C` | Typed headlines, a block cursor |
| **Quiet product** | A product launch | One product, one feature | Inter | Near black `#0E0E10`, white | One object, one line, lots of space |
| **Bright local** | A sunny Saturday | Food, fitness, family, local shops | Nunito, Caveat for accents | Mint cream `#F4FAF3`, warm ink `#2B2A28`, fresh green `#2FA36B` | Quick cuts, handwritten notes |
| **Chalkboard** | A good teacher | How it works, step by step | Gochi Hand | Board green `#24483E`, chalk white, yellow for the point | Draws on as you talk |

### Making the look

- **By hand:** set the font, colours and caption style in any editor and save them as a preset.
- **With an editor:** paste the row above into the brief from `ad-edit`.
- **With Claude Code:** Sabrina Ramonov's free ContentSkills app has ready made themes. The closest are `editorial`, `newsprint`, `phosphor` (for Terminal), `minimal` (for Quiet product), `lifestyle` (for Bright local) and `chalkboard`. https://github.com/blotato/contentskills

---

# SKILL: ad-script

*Use when someone wants a Meta, Facebook or Instagram video ad written or rewritten, including hooks, a teleprompter script, on-screen text, or the primary text and headline that go with it. Triggers include "write me an ad", "script this ad", "give me hooks" and "write the Meta copy".*

## Ad script

### Read first

Read `AD-BRAIN.md`. If it doesn't exist, offer `ad-setup`. If the person needs an ad right now, ask only for the client, the offer, the next step and the source of any number, then write.

Use only proof marked OK in the Proof table. Put any condition from the brain's Rules everywhere the claim appears: script, screen, headline and primary text. If the best claim has no source, write the ad without it and tell the owner what they'd need to get it back in.

### Pick one of each

One client. One problem. One promise. One next step. If the owner wants two of anything, that's two ads.

### Write twenty hooks, keep five

Write twenty, using at least five different patterns from `references/hooks.md`. Each one has to work in the first three seconds, name the client's situation or the outcome they want, and use real detail from the brain. If the brain has no real moment to use, write the scene you think fits, mark it `[check: does this happen?]`, and ask the owner. "Chronic back pain." is a topic. "You've stopped picking up the kids and started asking them to climb." is a moment.

Show all twenty, numbered, with your five picks at the top. The owner has the final choice. If they're in a hurry, carry on with your five and say so.

Recommend one and say why.

**Meta's personal attributes rule.** An ad can't say or suggest that it knows the viewer's health, finances, age, religion, race, sexuality, family status or similar. Describe the situation or the person you help instead.

| Not this | This |
|---|---|
| Do you have chronic back pain? | Getting out of the car shouldn't take a plan. |
| Struggling with debt? | We help people get on top of their repayments. |
| Are you over 60? | Pilates classes built for beginners of every age. |

Meta's guide: https://www.facebook.com/business/help/2557868957763449

So a "you've stopped picking up the kids" hook is fine for a parenting product and risky for a back clinic. For anything on that list, tell it as somebody else's moment: "He'd stopped picking up his kids."

### Write the script

Start at 80 to 120 spoken words, about 30 to 45 seconds. In order:

1. **Hook.** The winner from above.
2. **What it costs them.** The time, money or hassle of leaving it alone.
3. **What you do.** The outcome first, then the how in one line.
4. **Proof.** One piece, specific and sourced. If the hook is the proof, explain it in the next line and don't repeat it here.
5. **Offer.** What they get, the price if it helps, any condition that matters.
6. **Next step.** Two different endings to test. Each one asks for the same one action, said out loud. Meta gives you a fixed list of buttons, so pick the closest one.

Write it the way the owner talks. Short sentences. One idea each. A twelve year old could repeat it back. "Can" instead of "will" or "should", unless it's certain every time.

### Hand over

1. **Read this:** the spoken words only, one sentence per line, nothing in brackets. It goes straight on a teleprompter.
2. **On screen:** a short table of line, on-screen text, and what we see. Name the real thing to show (the actual shop, product, document or person), never a stock photo.
3. **Meta copy:** primary text, headline, description, button. The first line of the primary text has to work on its own.
4. **The other versions:** the four other hooks and the second ending. Five hooks and two endings on one body make ten ads to test. Only the ones that pass the gates get filmed. If the body leans on something hook 1 said, write one bridge line that carries it for the others. If one of the other hooks is the proof itself, cut the proof lines from the body for that version, so it isn't said twice.
5. **Sources:** every number in the ad, where it came from, and its date.

Save it as `ads/<ad-name>/script-v1.md`. A rewrite is `script-v2.md`, never an overwrite.

If something still needs checking, list it under **Check before filming**. Then run `ad-score` before anybody films.

## FILE: ad-script/references/hooks.md

## Hook patterns

Adapted from the `viral-hooks` library in Sabrina Ramonov's ContentSkills (MIT licence, https://github.com/blotato/contentskills), cut down and rewritten for paid ads.

Start from what the ad really has, not from the pattern you like.

| What you have | Pattern | Shape | Example (made up) |
|---|---|---|---|
| A result you can prove | Receipt | We [did this] for [who]. [Result]. | "41 of our clients bought last year. 38 paid their limit or less." |
| A view that splits the room | Contrarian | Most [people] think [belief]. [What you've seen instead]. | "The cheapest quote is usually the dearest kitchen." |
| A mistake buyers make | Mistake | Before you [action], check [one thing]. | "Before you sign a building quote, find the words 'provisional sum'." |
| Something you got wrong | Confession | We used to [wrong way]. Now we [fix]. | "We used to quote off photos. We don't any more." |
| A scene they'd recognise | Moment | [Time or place], [specific thing happening]. | "It's 6 am and the coffee machine's dead again." |
| A clear change | Before and after | [Task] used to take [x]. Now it takes [y]. | "Invoices used to take all of Friday. Now it's ten minutes." |
| One clear type of buyer | Call out | [Role or situation]. [Outcome or problem]. | "Cafe owners. Your bin's costing you more than your milk." |
| Something insiders know | Insider | What [industry] won't put on the brochure: [detail]. | "What nobody tells you about engineered stone benchtops." |
| An honest reason not to buy | Call off | Don't [buy this] if [condition]. | "Don't book us if you need it done by Friday." |

### Test every hook

1. **First three words.** Read them alone. They need a number, a name, a scene or a fight. "So today I" fails. "It's 6 am" passes.
2. **Swap test.** Could a competitor say it word for word? Then it needs a real detail.
3. **Payoff.** Does the rest of the ad answer it? If not, it's bait.
4. **Truth.** Could the owner prove it to somebody who rang up and asked?
5. **On mute.** Does the on-screen version make sense with no sound?

Cut "so", "just", "really", "basically" and "actually" from the front.

---

# SKILL: ad-score

*Use when someone wants a Meta ad script, raw take or finished video ad marked, checked, compared with an earlier version, or approved before filming or spending. Triggers include "score this ad", "is this ready", "which version is better", "check my ad" and "why isn't this a 9".*

## Ad score

Ten marks and two gates. The point isn't the number. It's knowing which line to fix, and never swapping a good ad for a worse one.

Read `AD-BRAIN.md`, then `references/scorecard.md`, before marking anything.

### 1. Mark the stage it's at

| Stage | Marks | Gates |
|---|---|---|
| Five checks (the quick version) | Client, Offer, Voice | Numbers, Sign off |
| Script (the full card) | Client, Offer, Hook, Proof, Voice | Numbers, Sign off |
| Raw take | Add Sound, Picture | Numbers, Sign off |
| Finished edit | Add Look, Flow, Reads on mute | Numbers, Sign off |

Use the five checks when they ask for them, or to run a quick mark over an old ad. Use the full card before anyone films. Compare a score only with another score from the same stage.

Mark only what you can check. If you can't hear the audio or see the picture, write **not marked** and ask the owner for the checks in the scorecard. Never guess a mark for something you haven't seen or heard.

### 2. Mark it cold

Whoever wrote the ad marks it too kindly. If you wrote it in this conversation, get a cold read: a fresh subagent given only the ad, the brain and the scorecard, or a new chat. If neither is possible, say the mark is a self mark.

Mark each category on its own, against its anchors in the scorecard. Quote the line that earned the mark. If you can't quote one, drop to the anchor below. No voice samples in the brain? Mark Voice on how it sounds out loud, 8 at most, and ask for a sample.

### 3. The gates

- **Numbers.** Every number, result, review and claim about the business has a source and a date in the Proof table. Prices and terms have to match the Offer section. A client's phrase used as an opening line, with nobody named, doesn't need a source. A review does. A placeholder still in the copy is a fail until it's filled.
- **Sign off.** Is the ad allowed to say it? Nothing breaks the brain's Rules, the industry's advertising rules or Meta's ad policies.

Run both gates over the spare hooks, the second ending and the Meta copy too. A spare hook or ending that fails is pulled until it's fixed, and doesn't cap the ad.

If the script, on-screen text or Meta copy fails either gate, the whole ad is capped at 6.0, however good the hook is. A claim you can't check is a fail until the owner shows you the source. If you haven't seen the page after the click, list it as not checked, and it has to be checked before the ad runs.

A pass here means you found nothing wrong. The person named in the brain still approves the ad, before it's filmed and again before it runs.

### 4. Report it like this

```
SCORE: [ad name] v[n], [stage], [date]
Overall: [x.x] out of 10 (before the cap: [x.x])   [self mark or cold mark]

Client  [n]  "[quote]" [why, in one line]
Offer     [n]  ...
(every category for this stage, or "not marked: what I need")

GATE Numbers   [pass or fail: which claim]
GATE Sign off  [pass or fail: which line]

Last version: [x.x]. This one: [x.x]. Keep: v[n]

Fix first
1. [category] "[the exact line]" then why, then the rewrite.
(three at most, biggest gain first)
```

Overall is the average of the marked categories to one decimal, then the cap. Under 9, recommend fixing it before they film. The owner has the final call. Say why each category lost its points.

### 5. Never go backwards

1. Rewrite, save it as the next version and mark it with the same scorecard.
2. Compare it with the best version so far, at the same stage.
3. **Lower? Keep the old one and say so.** The one exception is a rewrite that fixes a failed gate.
4. **Level?** The owner picks the one they'd rather say.
5. Stop at 9, or after three rounds. If it's stuck, say which mark is stuck and what the owner would have to bring to move it, such as a real client result or a better offer. Don't polish words to hide a weak offer.

If the owner asks for a line that would fail a gate, don't slip it in and don't quietly drop it. Say which gate it fails, show the closest line that passes, and mark that one.

Add each mark to `ads/<ad-name>/SCORES.md`: date, version, stage, overall, lowest category, kept or dropped.

### 6. Then read it out loud

At 9, ask the owner to read it out loud once and answer three questions. Is it clear? Is it true? Would you actually say that? Change whatever they trip on.

A 9 means the ad is ready to test. It doesn't predict results. Once it has run, write the real cost per client beside the score, and trust that number over this one.

Every fix that would apply to the next ad too goes in **Learned rules** in `AD-BRAIN.md`.

## FILE: ad-score/references/scorecard.md

## The scorecard

Use one decimal. 10 is rare. 8 means good with one clear fix. 5 means it could be anybody's ad.

### Script

**Client. Would the right person know it's for them?**
- 9 to 10: names one buyer by a situation they'd recognise, and the wrong buyer would scroll past.
- 7: clear audience, general situation.
- 4: could be for anyone.

**Offer. Is it worth stopping for, and is the next step obvious?**
- 9 to 10: a clear outcome, a reason to believe it, how soon, how little effort, and one next step that matches the button.
- 7: good outcome, but time, effort or the next step is fuzzy.
- 4: lists what you do and leaves them to work out why it matters.

**Hook. Do the first three seconds earn the next three?**
- 9 to 10: a specific scene, number or claim nobody else could say, and the ad pays it off.
- 7: clear but familiar.
- 4: a greeting, a logo, a topic or a warm up.

**Proof. Why should they believe you?**
- 9 to 10: one specific, sourced piece of proof about the exact promise, shown on screen.
- 7: real but general, such as years in business.
- 4: adjectives.
- No proof at all is a 3 at best.

**Voice. Would the owner say this to a client's face?**
- 9 to 10: sounds like the samples in the brain, one idea a sentence, no jargon.
- 7: natural, but a couple of lines sound written.
- 4: sounds like an ad, or like AI.

### Production

**Sound. Can you hear every word on a phone speaker?**
Ask the owner to play it on a phone at half volume, in a room with some noise, then once through headphones.
- 9 to 10: every word clear, no echo, wind, hum or clipping.
- 7: clear, with a little room sound.
- Below 6: film it again. No edit hides it.

**Picture. Can you see their eyes, and do they mean it?**
- 9 to 10: sharp, eyes lit, level, close, looking down the lens, with some life in the face.
- 7: fine, but flat light, a busy background or a wandering eye line.
- 4: dark, shaky, far away, or plainly reading.

### Edit

**Look. Does it look like one business made it, on purpose?**
- 9 to 10: one look throughout, and it shows the real thing whenever something is named.
- 7: tidy, with some stock footage or decoration.
- 4: clashing styles, or graphics that fight the face.

**Flow. Is there any second you'd cut?**
- 9 to 10: starts on the first word, no gaps or repeats, something changes whenever attention would drift.
- 7: one or two slow spots.
- 4: a slow start, long static stretches, or cuts that chop words.

**Reads on mute. Does it work with the sound off?**
- 9 to 10: captions right to the letter, big, high contrast, clear of the app's buttons, and the hook is on screen as text.
- 7: readable, with small slips or crowding.
- 4: missing, wrong, tiny or covered.

### The gates

**Numbers.** For each number, result, review and "best", "most" or "only": what's the source, what's the date, and does it say exactly what the ad says? "Our records", with nobody having looked, is a fail.

**Sign off.** Check each line for:
1. A promise. "Will", "should", "guaranteed", "always" and "never" need to be true every time.
2. Anything the brain says never to claim, or a disclaimer that's missing.
3. The industry's own rules. Some ban things that look harmless. In Australia, for example, testimonials about clinical care can't be used to advertise a regulated health service.
4. Meta's personal attributes rule, and any special category that applies, such as credit, jobs, housing or financial products.
5. The page after the click. Same offer, same price, same conditions.

This is a filter, not legal advice. In a regulated industry, a qualified person has the final say.

---

# SKILL: ad-shoot

*Use when someone is about to film a video ad, needs a shot list, asks what camera, mic, tripod or light to use, or has a take that looks or sounds bad. Triggers include "I'm filming today", "shot list", "what gear do I need" and "my audio is bad".*

## Ad shoot

Read `AD-BRAIN.md` and the best scored script. If the script failed a gate, or the person who signs off hasn't seen it, say so before they set up. If it hasn't had the full card, run `ad-score` first. The five checks alone aren't enough. If it's under 9, say what's holding it back and let them decide.

### Plan it around what they have

Use the gear and places in the brain. Suggest buying something only if it fixes a real problem, using `references/gear.md`. Sound first, then light, then camera.

Match the plan to the time they've got. With under half an hour, it's the sound test, the whole script twice, the best two hooks and one ending. Skip the rest of the takes list.

Give them one page they can read on a phone, saved as `ads/<ad-name>/shoot-plan.md`:

1. **Where and when.** One quiet spot that fits the ad. The real workplace beats a blank wall, unless there's no mic and it's noisy. Then quiet wins. Face a window, or open shade outside.
2. **Set up.** Phone upright (9:16), rear camera if someone can check the frame, eyes about a third from the top, close enough to see them. Lens cleaned. Aeroplane mode.
3. **Sound test.** Clip the mic a hand's width under the chin, wind cover on outside. No mic? Use the smallest quiet room, turn off fans and air con, and keep the phone within arm's reach. Record ten seconds, play it back on headphones, and fix it before going on.
4. **Takes, in this order.**
   - The whole script, twice.
   - All five hooks, each in a different spot or framing.
   - Both endings, twice each. Five hooks, one body and two endings make ten ads.
   - Ten seconds of silence in the same spot, which helps the edit.
5. **Shots to cover it.** Five to eight clips of the real thing each line names, ten seconds each, with nobody talking.

### Reading without looking like it

- With a second screen or a teleprompter app, put the text as close to the lens as it goes.
- With one phone and no app, read a sentence, look up, say it, stop. Then the next one. The gaps come out in the edit.
- Say the first line to one real person you know. Start talking straight away: no hello, no breath in.
- Fluffed a line? Stop, wait two seconds, say the whole sentence again. Keep recording.
- Do one take with more energy than feels comfortable. It's often the one that gets used.

### Before they pack up

Play back the start, middle and end of the best take on headphones. Then run `ad-score` on the raw take for Sound and Picture. Filming again now takes five minutes. Tomorrow it takes half a day.

Get written permission from anyone recognisable, and keep other people's screens, number plates and paperwork out of shot.

Copy the files somewhere backed up, named `<ad-name>_<hook or body>_<take>`.

## FILE: ad-shoot/references/gear.md

## Gear

Start with what's in your pocket. Buy the next thing only when it's the thing holding you back.

| Step | What | Why | What Mark uses |
|---|---|---|---|
| 1. Free | A recent phone, a window, a quiet room | Enough for a first ad | iPhone |
| 2. First buy | A clip-on wireless mic with a wind cover | Bad sound loses people faster than bad picture | DJI Mic 2 |
| 3. | A tripod, or a selfie stick that stands up by itself | Level, steady, hands free | Selfie stick tripod |
| 4. Outside | A small matte reflector | Lifts the shadows under your eyes | Pop-up reflector |
| 5. Inside | One large, soft key light | Even light at any time of day | Large key light |
| 6. If you move | A pocket gimbal camera | Smooth walk and talks | DJI Osmo Pocket 3 |

DJI also sells newer versions of the mic and the pocket camera. You don't need the latest one to make a good ad. Check that a mic plugs into your phone before you buy it.

### Quick fixes

| Problem | Fix |
|---|---|
| Echo | Smaller room, soft furnishings, mic closer |
| Wind | Wind cover on, back to the wind, or move behind a building |
| Dark eyes | Turn to face the light, or bounce some up with the reflector |
| Squinting or harsh shadows | Open shade, not full sun |
| Looks like reading | Move the text closer to the lens, use fewer words per screen |
| Looks flat | Step away from the wall, and get closer to the camera |

### The software

- **You need:** a Claude account, a phone, and a Meta ad account when you're ready to spend.
- **Best set up:** Claude Code, because it can keep your files in one folder, remember your rules and mark every version.
- **Handy:** a synced folder such as Dropbox, Google Drive or iCloud, so your phone footage lands where Claude can reach it.
- **Also works:** a Claude Project, ChatGPT, Gemini or Grok with the one-file version of this kit. You'll do more copying and pasting.

---

# SKILL: ad-edit

*Use when someone has footage for a Meta video ad and needs it cut, captioned, given a look, briefed to an editor or checked before upload. Triggers include "edit my ad", "brief my editor", "make an edit plan", "add captions" and "is this ready to upload".*

## Ad edit

Read `AD-BRAIN.md` (the Look and Rules sections), and the best scored script. Then get a transcript of what was really said: make one or ask for one. People change words on camera, so run the spoken words through the two gates again before cutting.

Not filmed yet? Write the plan from the script, mark the times as estimates, and update it from the transcript later.

### 1. Write the edit plan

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

### 2. Pick who cuts it

| Route | Good for | What to give them |
|---|---|---|
| **You, in any editor** | One or two ads | The table, plus the look as a preset |
| **An editor** | A batch | The table, the footage folder, the look row, one example ad they should match, and "ask before you change a word" |
| **Claude Code** | Lots of versions | ContentSkills, Sabrina Ramonov's free app: https://github.com/blotato/contentskills. It makes a storyboard you approve before it renders. |

If you can run commands and `ffmpeg` is installed, you can also do the basics yourself: trims, crops, captions and loudness. Work on copies. Never touch the raw files.

### 3. Hold it to the spec

- 9:16, 1080 by 1920, H.264 MP4.
- Captions two to four words at a time, high contrast, right to the letter.
- Keep words, faces and logos out of the top 14%, the bottom 35% and 6% of each side. If the ad carries a disclaimer or terms (a price condition counts), Meta says to keep the bottom 40% clear. Turn on the **Safe zone guardrail** in Ads Manager to check. https://www.facebook.com/business/help/980593475366490
- Even volume, with voice at about -14 LUFS, a common level for social video.
- Music only if it's licensed for ads. A song you can use in a normal post isn't automatically cleared for a paid one.

### 4. Check the finished file, not the project

Watch the exported file on a phone, start to finish:

1. Once on mute. Does it make sense?
2. Once with your eyes shut. Any gaps, clicks, clipped words or jumps in volume?
3. Once reading every word on screen out loud. Any typos, wrong numbers or missing conditions?

Then run `ad-score` on the finished edit. If you can't watch or hear the file, ask the owner for the answers.

### 5. Pack it up

- `ads/<ad-name>/final/<ad-name>_<hook>_<ending>_v<n>.mp4`, one per pairing
- The Meta copy from the script
- The score, the sources, and who signed off and when

Before spending: click the button yourself, check that the page has the same offer, price and conditions, and that somebody will answer the enquiry. What happens in Ads Manager is outside this kit.

---

# Credits and third party notices

## ContentSkills, by Sabrina Ramonov and Blotato

The hook patterns in the `ad-script` skill (`references/hooks.md`) are adapted from the `viral-hooks` library in ContentSkills, https://github.com/blotato/contentskills. The kit also points to ContentSkills as one way to edit. No ContentSkills code, themes or media are included here. Sabrina Ramonov and Blotato haven't reviewed or endorsed this kit.

MIT License

Copyright (c) 2026 Blotato

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.

## Ideas this kit leans on

Written in our own words from their published work. Neither has reviewed or endorsed this kit, and no text from their books is included.

- **Alex Hormozi**, author of $100M Offers and $100M Leads: judging an offer by its outcome, likelihood, time and effort, and filming many hooks for one body.
- **Allan Dib**, author of The 1-Page Marketing Plan and Lean Marketing: one target client, one clear message, plain words.

Meta, Facebook, Instagram, Claude, ChatGPT, Gemini, Grok, DJI and other names belong to their owners. This is an independent kit.

