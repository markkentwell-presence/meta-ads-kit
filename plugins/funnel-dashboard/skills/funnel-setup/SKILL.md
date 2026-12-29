---
name: funnel-setup
description: Use when someone wants to build a funnel dashboard, see which ads bring customers, or has no "9. Funnel" section in their AD-BRAIN.md yet. Also when their funnel steps, prices or targets change. Triggers include "build my funnel dashboard", "set up my funnel", "which ads are working" and "what should I measure".
---

# Funnel setup

A short interview that ends with a dashboard the owner can open. It works for any business where people talk to someone before they buy: trades, clinics, agencies, advisers, coaches, builders.

One dashboard follows one type of customer. Mixing two hides which one is working, so start with the one that matters most and offer a second dashboard later.

## Show them the end first

If they haven't seen it, tell them what they're building in two sentences: a page that shows seven steps from ad to customer, marks the one losing the most, and shows which ad brings customers and not just leads. They can see a worked example with made-up numbers in the kit.

## Before the first question

1. Look for `AD-BRAIN.md`. Read it, and never ask for something it already answers. Customer, offer, next step, gross profit and what they can pay for a customer are often there.
2. No file? Ask these five first, one at a time. They're the same first five the Meta Ads Kit asks, so nobody has to answer twice later. Save the answers under the kit's headings: `## 1. Business`, `## 2. Customers`, `## 3. Offer`.
   1. What do you sell, and what is one customer worth to you in gross profit?
   2. Who's your best type of customer, and what happens that makes them need you?
   3. What stops them buying, and what words do they use when they tell you?
   4. What's the offer, the price and any conditions?
   5. What's the one next step after the ad, and what happens after they click?
3. Look at which connectors are available to you now. Don't ask about tools you can already see.
4. Say it takes about ten minutes, and they can say "skip" or "I don't know" to anything.

## The interview

One question at a time. Draft an answer when you can and ask them to correct it, because that's faster than starting from nothing.

**1. The steps.** Show the standard seven and ask what each is called in their business.

| id | Step | Usually means |
|---|---|---|
| `seen` | Saw the ad | Times the ads were shown |
| `clicked` | Clicked | Link clicks to their page |
| `details` | Gave details | Left a name and number |
| `booked` | Booked a call | Picked a time for a call, visit or consult |
| `showed` | Turned up | It happened |
| `fit` | Right fit | Has the money, the need and the timing |
| `bought` | Bought | Signed, or paid the first payment |

Rename freely, and use their word for a customer (client, patient, member), but keep the ids, because the headlines and suggestions use them. Drop a step they don't have. Add one only if people get lost there, such as a second meeting before a quote. A new step needs its own `try` list of two to four ideas. Keep it to nine at most, and always keep `bought`.

If they use Meta's instant forms there may be no page visit. Keep `clicked`, and say in its `means` line that it's a click on the ad.

**2. The money.** Four numbers, rough is fine:
- Gross profit from an average customer: price, less what it costs to deliver.
- What the customer pays up front, and when the rest arrives. If there's a second payment that depends on something happening later, record the two separately, and ask how many people who sign never get that far. Work out the average gross profit after allowing for them.
- Other weekly costs of getting customers: agency, tools, someone's time.
- The most they'd spend on ads to win one customer.

If they don't know the last one, show the sum: gross profit, divided by the return they want on each dollar. With $15,000 gross profit and a $3 target, that's $5,000 all up. If half of it goes on people, $2,500 is left for ads. The return target is their call. Don't call any number an industry standard.

**3. Targets.** For each step, the share they want to get through from the step before.
- Best: their own last three months. Offer to work it out once a tool is connected, and set the target a little above it.
- No history: leave the target out. The page still works and shows the rate alone. It can't name a biggest leak until there are targets, so book a date to set them, after four weeks of numbers.
- Never invent an industry average. If they want one, look it up, give the source and date, and save it as a note.

**4. The tools.** What they run ads in, where leads land, how calls get booked, and where a win gets recorded.

**5. The question that decides everything: "Does your CRM save which ad each lead came from?"**
Without it the page can show the funnel, but not which ad brings customers. If they aren't sure, `funnel-connect` checks. If it's a no, fix it first, because it only works for leads that arrive after the fix.

## Save it

Add this to `AD-BRAIN.md`. Leave every other section alone. If you can't write files, give them the whole updated file to download.

```
## 9. Funnel
- Customer this follows:
- Steps (id, our name, what counts, where the number comes from, target):
- Gross profit per customer:
- Paid up front, and what's paid later (when, how much, how many get there):
- Other weekly costs:
- Most we'll spend on ads per customer:
- Return target per $1:
- Tools connected:
- Does the CRM save the ad: yes / no / fixed on [date]
- Changes made (date, step, what we changed, what happened):
```

Their prices and margins are in this file. Tell them once not to put it in a public folder or repo.

## Then keep going

1. Run `funnel-connect` for their tools.
2. Run `funnel-refresh` to build the first page. If nothing is connected yet, build it with their own steps and any numbers they can give you by hand. A page with gaps in it is still useful, because it shows what they can't see.
3. Finish with the page, the one step to look at first, and the biggest thing that's not tracked. Then stop.
