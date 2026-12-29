# funnel-data.json

```json
{
  "sample": false,
  "updated": "9 February 2026",
  "business": { "name": "", "customer": "the one type of customer this follows", "customerWord": "client", "currency": "AUD" },
  "scope": "People who came from Meta ads only.",
  "minSample": 30,
  "stages": [
    { "id": "seen", "name": "Saw the ad", "means": "Times your ads were shown.", "source": "Meta, impressions" },
    { "id": "clicked", "name": "Clicked", "means": "", "source": "", "target": 0.01 }
  ],
  "economics": {
    "grossProfitPerClient": 0, "cashAtSigning": 0, "otherWeeklyCosts": 0,
    "maxAdSpendPerClient": 0, "targetReturn": 0,
    "payments": [
      { "id": "first", "name": "First half, when they sign", "amount": 0 },
      { "id": "second", "name": "Second half, when the job is done", "amount": 0,
        "owing": { "amount": 0, "people": 0, "note": "Signed, and not finished yet." } }
    ]
  },
  "weeks": [
    { "start": "2026-01-05", "spend": 0, "fees": 0, "paid": { "first": 0, "second": 0 }, "counts": { "seen": 0, "clicked": 0, "details": 0, "booked": 0, "showed": 0, "fit": 0, "bought": 0 } }
  ],
  "ads": {
    "window": "12 January to 8 February 2026", "weeks": 4,
    "rows": [ { "name": "", "audience": "new", "spend": 0, "clicks": 0, "details": 0, "booked": 0, "showed": 0, "fit": 0, "bought": 0 } ]
  },
  "speedToLead": { "medianMinutes": 0, "targetMinutes": 5, "withinTarget": 0.0 },
  "content": { "window": "", "rows": [ { "name": "", "platform": "", "views": 0, "savesShares": 0, "leads": 0 } ] },
  "sources": [ { "tool": "HubSpot", "gives": "Leads, calls and customers", "status": "connected", "read": "9 February 2026" } ],
  "notes": [ "Targets are our own, not industry averages." ]
}
```

| Field | Rule |
|---|---|
| `stages` | In funnel order. The first has no target. `target` is a share of the step before: 0.3 is 30%. Leave it out if they haven't set one. Add `"try": ["", ""]` to a step you invented. |
| `minSample` | How many people must enter a step before the page will call it the biggest leak. Leave it at 30 unless the owner has a reason. |
| `economics` | All in the business's currency. `cashAtSigning` is what the customer pays up front. `otherWeeklyCosts` doesn't include ad spend. Leave a field out if it isn't known. |
| `customerWord` | What they call a customer: client, patient, member. Leave it out for "customer". Add `customerWordPlural` if it isn't just an added s. |
| `payments` | Only when customers pay in stages. `paid` in each week is dollars received that week, whoever signed when. `amount` is the usual size of one payment. `owing` is what signed customers still have to pay today. Leave all of it out if people pay once. |
| `weeks` | Oldest first, seven days apart, no gaps, finished weeks only. `fees` is the full value signed that week, paid or not. |
| `ads.rows` | One row per ad. `audience` is `new` or `warm`. Use `null` when the CRM didn't save the ad. |
| `speedToLead`, `content` | Leave out what they don't have. |
| `sources.status` | `connected`, `by hand` or `not connected`. |
| `notes` | Anything a reader needs to trust the page: estimates, a tracking fix and its date, how a step is counted. |

The page does its own sums. Never add rates, costs or totals to the file.

**The biggest leak** is the step furthest below its own target, out of the steps with enough people going into them. It isn't the step with the lowest percentage, because clicks are always low.

## Checks, if you can't run build.py

1. Weeks are seven days apart, with no gaps, and the last one is finished.
2. No step is bigger than the step before it. If one is, it's counting people who didn't come from ads.
3. For each step, the ad rows add up to no more than the latest four weekly rows.
4. Every target is between 0 and 1.
5. There isn't a name, email or phone number of a lead anywhere.
