# HubSpot

The connector works with every HubSpot plan, including the free one. Claude's side needs a paid Claude plan, and a HubSpot Super Admin may have to connect it first. Queries were checked in December 2026.

## Weekly counts

Use `query_crm_data`. It takes a small version of SQL: no aliases, no joins you write yourself, no `HAVING`. Weeks start on Monday. Change the dates.

**Gave details**
```sql
SELECT DATE_TRUNC(createdate,'WEEK'), COUNT(*) FROM CONTACT
WHERE createdate BETWEEN '2026-01-05' AND '2026-02-01' AND hs_analytics_source = 'PAID_SOCIAL'
GROUP BY DATE_TRUNC(createdate,'WEEK')
```

**Booked, by the day they booked**
```sql
SELECT DATE_TRUNC(hs_createdate,'WEEK'), COUNT(*) FROM MEETING_EVENT
WHERE hs_createdate BETWEEN '2026-01-05' AND '2026-02-01' AND CONTACT.hs_analytics_source = 'PAID_SOCIAL'
GROUP BY DATE_TRUNC(hs_createdate,'WEEK')
```

**Turned up**
```sql
SELECT DATE_TRUNC(hs_meeting_start_time,'WEEK'), SUM(hs_outcome_completed_count), SUM(hs_outcome_no_show_count), COUNT(*) FROM MEETING_EVENT
WHERE hs_meeting_start_time BETWEEN '2026-01-05' AND '2026-02-01' AND CONTACT.hs_analytics_source = 'PAID_SOCIAL'
GROUP BY DATE_TRUNC(hs_meeting_start_time,'WEEK')
```
If completed is near zero but meetings are happening, nobody is marking outcomes. Record `showed` as `null`, not 0, and tell the owner: after each call, set the meeting outcome to Completed or No show.

**Right fit**, if they use HubSpot's lifecycle stages
```sql
SELECT DATE_TRUNC(hs_v2_date_entered_salesqualifiedlead,'WEEK'), COUNT(*) FROM CONTACT
WHERE hs_v2_date_entered_salesqualifiedlead BETWEEN '2026-01-05' AND '2026-02-01' AND hs_analytics_source = 'PAID_SOCIAL'
GROUP BY DATE_TRUNC(hs_v2_date_entered_salesqualifiedlead,'WEEK')
```
Ask what they really use. It might be a lead status, a deal stage or their own tick box.

**Bought, and what it was worth**
```sql
SELECT DATE_TRUNC(closedate,'WEEK'), COUNT(*), SUM(amount_in_home_currency) FROM DEAL
WHERE closedate BETWEEN '2026-01-05' AND '2026-02-01' AND hs_is_closed_won = 'true' AND CONTACT.hs_analytics_source = 'PAID_SOCIAL'
GROUP BY DATE_TRUNC(closedate,'WEEK')
```
A deal with no amount comes back as "Unassigned". Count the win, and list how many have no value.

**Paid in stages.** One won deal has one close date, so it can't show two payments. Use a date field for the second payment, a second deal, or their invoicing tool. If there's nothing, ask for the total each week and mark it `by hand`.

**Speed to lead** is `hs_time_to_first_engagement` on the contact. Look at the unit before you use it, and use the middle value, because one lead called a month late wrecks an average.

## Things that catch people out

- `PAID_SOCIAL` covers every paid social network, not only Meta. If they advertise elsewhere, narrow it with `hs_analytics_source_data_1`, or with the ad property below.
- Leads from Meta instant forms can land under a different source. Check a recent one and see what HubSpot wrote.
- One person can book twice. If bookings look high, count people and not meetings.
- A week that's missing from the answer had none. Write 0. Something nobody records is `null`.

## Save the ad on each lead

HubSpot doesn't have a ready-made property for the exact ad. The owner sets this up once, about 15 minutes, and it works for leads from then on.

1. **Make two contact properties**, single-line text: `utm_campaign` and `utm_content`. Check the **internal name** of each one, because that's what has to match.
2. **Add them to the form** as hidden fields, with the same internal names. A HubSpot form fills them from the page address.
3. **In Meta**, at the ad level under Tracking, put this in URL parameters:
   `utm_source=facebook&utm_medium=paidsocial&utm_campaign={{campaign.name}}&utm_content={{ad.id}}`
   Keep `paidsocial` as it is. That's how HubSpot knows to file the visit under Paid Social.
   The ad's id is safer than its name, because names change. Match ids to names when you build the table.
4. **Test it.** Open the page with `?utm_content=test123` on the end, fill in the form, and check the contact.

Things that break it: a booking tool on another site that drops the end of the address, a button that sends people to a second page before the form, and editing a live ad, which can send it back through Meta's review. Put the parameters on new ads first.

For Meta's instant forms, HubSpot's own ads connection carries the ad details across. Check one lead to see where they land.

Then count each step by ad, adding `AND utm_content IS NOT NULL` and grouping by `utm_content`. For meetings and deals, use `CONTACT.utm_content`.
