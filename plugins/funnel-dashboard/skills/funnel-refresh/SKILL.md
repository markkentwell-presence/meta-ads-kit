---
name: funnel-refresh
description: Use when building the funnel dashboard page for the first time or updating it with new numbers. Triggers include "refresh my funnel", "update my dashboard", "build the dashboard", "pull this week's numbers" and a weekly schedule.
---

# Refresh the dashboard

One page, `dashboard.html`, built from one data file, `funnel-data.json`. You change the data. You never retype the page.

## Steps

1. **Read section 9 of `AD-BRAIN.md`** for the steps, targets, tools and how each number is counted. No section 9? Run `funnel-setup`.
2. **Open the last `funnel-data.json`** if there is one. Keep its history. Pull the weeks that are missing, and pull the last four again, because calls and wins get logged late.
3. **Pull the numbers** with the recipes in the `funnel-connect` skill's `references` folder. Full weeks only, Monday to Sunday. Go back 12 weeks on the first run if the tools have it.
4. **Fill in the data file.** `references/data-format.md` has every field. `sample` must be `false` for a real business.
5. **Check and build:**
   ```
   python3 scripts/build.py funnel-data.json dashboard.html
   ```
   `scripts/build.py` is in this skill's folder. It stops on a problem and prints warnings. Fix the problems at the source. Never change a number to make the check pass. Tell the owner about any warning that matters.
   Can't run Python? Copy `assets/dashboard-template.html`, replace the `{}` between the `funnel-data` script tags with the JSON, and write every `<` in it as `\u003c`. Go through the checks at the end of `references/data-format.md` yourself.
6. **Look at the page** if you can open it. The headline, the ad table and the dates should all make sense together.
7. **Hand it over.** If you can publish a private page, such as a Claude artifact, use the same one each time so the link never changes. Otherwise give them the file, which opens in any browser. Never make it public or share it unless the owner asks. It has their margins in it.
8. **Give the short read** from `funnel-review`, in five lines or fewer.

## Honest numbers

- **`null` means not tracked. `0` means it was tracked and there were none.** Mixing them up is the worst mistake you can make here.
- Never estimate a missing number to fill a gap. The page says "Not tracked", and that's useful.
- Every step after the click counts only people who came from ads.
- A failed pull keeps the old numbers and the old date. Say which tool failed.
- The ad table covers the latest four weeks, and `ads.weeks` says so.

## Their brand

The first line of the page's styles has four colours. On the first build, swap in theirs from section 7 of `AD-BRAIN.md`, in their own copy of the template, and build with `--template`. Check that text is still easy to read on each colour. Ask nothing about it if there's nothing there.

## Every week

After the first good build, offer once to run this every Monday morning, if you can schedule tasks. If they say yes, the task should: refresh, rebuild the same page, and send the short read. It should never change an ad or a contact.
