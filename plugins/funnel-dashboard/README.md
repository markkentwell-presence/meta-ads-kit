# Funnel Dashboard

A plugin for Claude that asks you a few questions, then helps you build a dashboard for your own funnel: from someone seeing your Meta ad to that person becoming a client.

It's for businesses where people talk to you before they buy: trades, clinics, agencies, advisers, coaches, builders. Made by Mark Kentwell as the general version of the kind of dashboard he uses in his own business.

![Example dashboard for a made-up business](example/dashboard.png)

Open [`example/dashboard.html`](example/dashboard.html) in your browser to try it. Wattlebird Buyers Agency is made up, and so is every number.

## What it shows you

- **Seven steps:** saw the ad, clicked, gave details, booked a call, turned up, right fit, bought.
- **The biggest leak:** the step furthest below the target you set, and what fixing it could be worth.
- **Which ad brings clients,** and not just cheap leads. In the example, one ad gets leads at $20 and the other at $80. The $80 one wins clients for a quarter of the price.
- **The money:** cost per lead, per booked call, per right-fit call and per client, and what comes back for each dollar. If you're paid in stages, it keeps what's been paid apart from what's still to come.
- **New people and retargeting, kept apart,** because one always looks cheaper.
- **How fast you call new leads.**

## Install

**The Claude app.** Download `funnel-dashboard.zip`. Open **Customize**, then **Plugins**, choose **Add**, then **Upload plugin**, and pick the ZIP. Skills need code execution switched on in your settings.

**Claude Code.**
```
/plugin marketplace add markkentwell-presence/meta-ads-kit
/plugin install funnel-dashboard@meta-ads-kit
```

**ChatGPT, Gemini, Grok or a plain Claude Project.** Add `FUNNEL-DASHBOARD-ONE-FILE.md` and `dashboard-template.html` to the project's files, and say **"Follow the funnel dashboard file. Build my funnel dashboard."**

## Then say

**"Build my funnel dashboard."**

It takes about ten minutes. Already used the Meta Ads Kit? It reads your `AD-BRAIN.md` and only asks what's missing.

After that:
- "Refresh my funnel."
- "What should I fix this week?"
- "Which ad should I turn off?"
- "Connect HubSpot."

## What you connect

| | Tool | Why |
|---|---|---|
| **Start with** | Meta Ads Manager | What you spent, and who clicked |
| | HubSpot, or your own CRM | Who booked, turned up and bought |
| **If you want** | Metricool, Blotato, Windsor.ai or Supermetrics | How your unpaid posts are doing |
| **No tools yet** | A spreadsheet | It works with a typed list |

You connect them yourself in Claude's connector settings. Some have paid plans, so check their own pricing pages. You don't need any optional one to start.

## Good to know

- **It only reads.** It never changes your ads, contacts or posts.
- **It keeps totals, not people.** No names, emails or phone numbers go in the dashboard.
- **Your page is private** unless you share it. Your margins are in it, so don't put it in a public repo.
- **The dashboard doesn't update by itself.** Ask Claude to refresh it, or let it run each Monday.
- **To see which ad a client came from, your CRM has to save the ad on each lead.** The plugin checks, and shows you how to fix it. It only works for leads that come in after the fix.
- **Small numbers can fool you.** The page says when it's too early to judge.
- AI makes mistakes. Check a number against the tool it came from before you make a big decision on it.

## The four skills

| Skill | What it does |
|---|---|
| `funnel-setup` | The interview |
| `funnel-connect` | Connects your tools and checks the numbers match |
| `funnel-refresh` | Pulls the numbers and builds the page |
| `funnel-review` | Tells you the one thing to fix this week |

Not connected with or endorsed by Meta, HubSpot or any tool named here. Free to use, change and share under the [MIT licence](LICENSE).
