---
name: ad-score
description: Use when someone wants a Meta ad script, raw take or finished video ad marked, checked, compared with an earlier version, or approved before filming or spending. Triggers include "score this ad", "is this ready", "which version is better", "check my ad" and "why isn't this a 9".
---

# Ad score

Ten marks and two gates. The point isn't the number. It's knowing which line to fix, and never swapping a good ad for a worse one.

Read `AD-BRAIN.md`, then `references/scorecard.md`, before marking anything.

## 1. Mark the stage it's at

| Stage | Marks | Gates |
|---|---|---|
| Five checks (the quick version) | Client, Offer, Voice | Numbers, Sign off |
| Script (the full card) | Client, Offer, Hook, Proof, Voice | Numbers, Sign off |
| Raw take | Add Sound, Picture | Numbers, Sign off |
| Finished edit | Add Look, Flow, Reads on mute | Numbers, Sign off |

Use the five checks when they ask for them, or to run a quick mark over an old ad. Use the full card before anyone films. Compare a score only with another score from the same stage.

Mark only what you can check. If you can't hear the audio or see the picture, write **not marked** and ask the owner for the checks in the scorecard. Never guess a mark for something you haven't seen or heard.

## 2. Mark it cold

Whoever wrote the ad marks it too kindly. If you wrote it in this conversation, get a cold read: a fresh subagent given only the ad, the brain and the scorecard, or a new chat. If neither is possible, say the mark is a self mark.

Mark each category on its own, against its anchors in the scorecard. Quote the line that earned the mark. If you can't quote one, drop to the anchor below. No voice samples in the brain? Mark Voice on how it sounds out loud, 8 at most, and ask for a sample.

## 3. The gates

- **Numbers.** Every number, result, review and claim about the business has a source and a date in the Proof table. Prices and terms have to match the Offer section. A client's phrase used as an opening line, with nobody named, doesn't need a source. A review does. A placeholder still in the copy is a fail until it's filled.
- **Sign off.** Is the ad allowed to say it? Nothing breaks the brain's Rules, the industry's advertising rules or Meta's ad policies.

Run both gates over the spare hooks, the second ending and the Meta copy too. A spare hook or ending that fails is pulled until it's fixed, and doesn't cap the ad.

If the script, on-screen text or Meta copy fails either gate, the whole ad is capped at 6.0, however good the hook is. A claim you can't check is a fail until the owner shows you the source. If you haven't seen the page after the click, list it as not checked, and it has to be checked before the ad runs.

A pass here means you found nothing wrong. The person named in the brain still approves the ad, before it's filmed and again before it runs.

## 4. Report it like this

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

## 5. Never go backwards

1. Rewrite, save it as the next version and mark it with the same scorecard.
2. Compare it with the best version so far, at the same stage.
3. **Lower? Keep the old one and say so.** The one exception is a rewrite that fixes a failed gate.
4. **Level?** The owner picks the one they'd rather say.
5. Stop at 9, or after three rounds. If it's stuck, say which mark is stuck and what the owner would have to bring to move it, such as a real client result or a better offer. Don't polish words to hide a weak offer.

If the owner asks for a line that would fail a gate, don't slip it in and don't quietly drop it. Say which gate it fails, show the closest line that passes, and mark that one.

Add each mark to `ads/<ad-name>/SCORES.md`: date, version, stage, overall, lowest category, kept or dropped.

## 6. Then read it out loud

At 9, ask the owner to read it out loud once and answer three questions. Is it clear? Is it true? Would you actually say that? Change whatever they trip on.

A 9 means the ad is ready to test. It doesn't predict results. Once it has run, write the real cost per client beside the score, and trust that number over this one.

Every fix that would apply to the next ad too goes in **Learned rules** in `AD-BRAIN.md`.
