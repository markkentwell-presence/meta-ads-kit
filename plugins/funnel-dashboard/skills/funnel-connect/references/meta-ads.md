# Meta Ads Manager

Meta's own connector is in Claude's connector directory. It needs access to the ad account through the owner's Meta login. Tool and field names were checked in December 2026. If one is refused, ask the connector for its current field list.

## What to pull

With `ads_get_ad_entities`:

| For | Level | Fields | Dates |
|---|---|---|---|
| Weekly rows | `ad_account`, or `campaign` for one customer type | `amount_spent`, `impressions`, `inline_link_clicks`, `reach`, `frequency` | The full weeks, `time_increment` `"7"` |
| Ad table | `ad` | The same, plus `name` | One range that covers the latest 4 weeks |

- `seen` is `impressions`. `clicked` is `inline_link_clicks`, not all clicks, because all clicks includes likes and "see more".
- Make the range start on a Monday so weeks line up with the CRM.
- Amounts come back in the account's own currency, in dollars and not cents. Check one number against Ads Manager.
- Only include campaigns for the customer this dashboard follows.
- `landing_page_view` is a useful check. If far fewer people land than click, the page is slow or broken.

## New people and retargeting

Mark an ad `warm` when its ad set targets people who already know the business: site visitors, video viewers, a customer list. Otherwise it's `new`. If the ad set isn't clear, ask. Retargeting nearly always looks cheaper because someone else's ad did the introduction, so never compare the two directly.

Meta also spends some of a "new people" budget on people who know the business. If they've set up audience segments in Meta, use that breakdown.

## What Meta can't tell you

Meta knows who filled in a form. It doesn't know who turned up, who was a right fit, or who paid, unless the CRM sends that back. Take every step after `clicked` from the CRM.

Sending right-fit leads back to Meta helps it find more of them. That's a job inside Meta and the CRM, and worth doing once the counts are right.
