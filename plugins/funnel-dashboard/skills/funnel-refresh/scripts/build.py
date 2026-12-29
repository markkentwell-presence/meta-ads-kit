#!/usr/bin/env python3
"""Check funnel-data.json and put it into the dashboard page.

  python3 build.py funnel-data.json dashboard.html [--template dashboard-template.html]

Problems stop the build. Warnings print, and the page is still made.
Needs nothing beyond Python 3.
"""
import argparse, datetime, json, re, sys
from pathlib import Path

TAG = re.compile(r'(<script type="application/json" id="funnel-data">).*?(</script>)', re.S)
CONTACT = re.compile(r'[\w.+-]+@[\w-]+\.\w+|(?<![\d,.])\+?\d(?:[ ()-]?\d){8,14}(?![\d,.])')
SECONDARY = ('grossProfitPerClient', 'cashAtSigning', 'otherWeeklyCosts', 'maxAdSpendPerClient', 'targetReturn')


def number(v):
    return isinstance(v, (int, float)) and not isinstance(v, bool)


def strings(v, path=''):
    if isinstance(v, dict):
        for k, x in v.items():
            yield from strings(x, f'{path}.{k}')
    elif isinstance(v, list):
        for i, x in enumerate(v):
            yield from strings(x, f'{path}[{i}]')
    elif isinstance(v, str):
        yield path.lstrip('.'), v


def check(d):
    bad, warn = [], []
    stages, weeks = d.get('stages') or [], d.get('weeks') or []
    ids = [s.get('id') for s in stages]
    if len(stages) < 3:
        bad.append('stages: needs at least three steps.')
    if None in ids or len(set(ids)) != len(ids):
        bad.append('stages: every step needs its own id.')
    if 'bought' not in ids:
        bad.append('stages: one step must have the id "bought", or cost per customer can\'t be worked out.')
    for s in stages:
        for k in ('name', 'means', 'source'):
            if not s.get(k):
                bad.append(f'stages: {s.get("id")} has no {k}.')
        t = s.get('target')
        if t is not None and not (number(t) and 0 < t <= 1):
            bad.append(f'stages: the target for {s.get("id")} must be a share, such as 0.3 for 30%.')

    dates = []
    for w in weeks:
        label = w.get('start')
        try:
            dates.append(datetime.date.fromisoformat(label))
        except (TypeError, ValueError):
            bad.append(f'weeks: "{label}" is not a date like 2026-01-05.')
        counts = w.get('counts') or {}
        for k, v in [('spend', w.get('spend')), ('fees', w.get('fees')), *((i, counts.get(i)) for i in ids)]:
            if v is not None and not (number(v) and v >= 0):
                bad.append(f'weeks: {label} {k} must be a number, or null when it isn\'t tracked.')
        for k in counts:
            if k not in ids:
                bad.append(f'weeks: {label} has a count for "{k}", which isn\'t one of the steps.')
    payments = (d.get('economics') or {}).get('payments') or []
    pay_ids = [q.get('id') for q in payments]
    for q in payments:
        if not q.get('id') or not q.get('name'):
            bad.append('economics: every payment needs an id and a name.')
    for w in weeks:
        for k, v in (w.get('paid') or {}).items():
            if k not in pay_ids:
                bad.append(f'weeks: {w.get("start")} has a payment "{k}", which isn\'t in economics.payments.')
            elif v is not None and not (number(v) and v >= 0):
                bad.append(f'weeks: {w.get("start")} payment {k} must be a dollar amount, or null.')
    if any((b - a).days != 7 for a, b in zip(dates, dates[1:])):
        bad.append('weeks: must run in order, seven days apart, with no gaps. Use 0 for a quiet week.')
    if dates and dates[-1] + datetime.timedelta(7) > datetime.date.today():
        warn.append('The last week isn\'t finished yet, so it will look worse than it is. Leave it out.')
    if bad:
        return bad, warn

    def total(rows, k):
        v = [(r.get('counts') or {}).get(k) for r in rows]
        return sum(v) if v and None not in v else None

    recent = weeks[-4:]
    for s in stages:
        if weeks and total(recent, s['id']) is None:
            warn.append(f'{s["name"]}: not tracked in at least one recent week. The page will say so.')
    for a, b in zip(stages, stages[1:]):
        x, y = total(recent, a['id']), total(recent, b['id'])
        if x is not None and y is not None and y > x:
            warn.append(f'{b["name"]} ({y}) is higher than {a["name"]} ({x}). Check both count the same people, such as paid leads only.')
    for k in SECONDARY:
        if not number((d.get('economics') or {}).get(k)):
            warn.append(f'economics: {k} is missing, so part of the money section will be left blank.')

    ads = d.get('ads') or {}
    if ads.get('rows'):
        n = ads.get('weeks')
        if not (isinstance(n, int) and 0 < n <= len(weeks)):
            bad.append('ads: "weeks" must say how many of the latest weeks the ad rows cover.')
        else:
            for k in ['spend', *ids[1:]]:
                field = 'clicks' if k == 'clicked' else k
                parts = [r.get(field) for r in ads['rows']]
                whole = sum(w.get('spend') or 0 for w in weeks[-n:]) if k == 'spend' else total(weeks[-n:], k)
                if None in parts or whole is None:
                    continue
                if sum(parts) > whole * 1.02:
                    bad.append(f'ads: {k} adds up to {sum(parts):g} across the ads, but the weekly rows say {whole:g}.')
                elif sum(parts) < whole * .98:
                    warn.append(f'ads: {whole - sum(parts):g} of {whole:g} {k} aren\'t matched to an ad.')
    for path, text in strings(d):
        if CONTACT.search(text) and not re.fullmatch(r'\d{4}-\d\d-\d\d', text):
            bad.append(f'{path}: looks like an email or phone number. Keep people\'s details out of this file.')
    return bad, warn


def main():
    p = argparse.ArgumentParser(description='Build the funnel dashboard.')
    p.add_argument('data', type=Path)
    p.add_argument('out', type=Path)
    p.add_argument('--template', type=Path, default=Path(__file__).resolve().parent.parent / 'assets' / 'dashboard-template.html')
    a = p.parse_args()
    try:
        d = json.loads(a.data.read_text(encoding='utf-8'))
    except json.JSONDecodeError as e:
        sys.exit(f'{a.data} isn\'t valid JSON: {e}')
    bad, warn = check(d)
    for m in warn:
        print('Warning:', m)
    if bad:
        sys.exit('\n'.join('Problem: ' + m for m in bad))
    # "<" is escaped so no text in the data can close the script tag early.
    blob = json.dumps(d, ensure_ascii=False, indent=1).replace('<', '\\u003c')
    page, n = TAG.subn(lambda m: m[1] + blob + m[2], a.template.read_text(encoding='utf-8'))
    if n != 1:
        sys.exit('Problem: the template has lost its funnel-data block. Use a fresh copy.')
    a.out.write_text(page, encoding='utf-8')
    print(f'Made {a.out} from {len(d.get("weeks") or [])} weeks.')


if __name__ == '__main__':
    main()
