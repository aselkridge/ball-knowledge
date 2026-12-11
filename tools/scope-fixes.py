#!/usr/bin/env python3
"""Apply the skeptics' survivors to the scope cut's result.json, in place.

usage: python3 tools/scope-fixes.py design/scope-cut-2026-11-05/result.json

Every fix is a literal replacement inside the readers' own text, asserted to
hit exactly as many times as expected, so the record shows what the skeptics
changed and nothing else. Run once; a second run fails its asserts because
the old words are gone. The findings themselves are in the same directory's
skeptics-<lens>.json files.
"""
import json, re, sys

P = sys.argv[1]
R = json.load(open(P))

applied = []


def walk(obj, fn):
    """Apply fn to every string in the structure; return the rebuilt structure."""
    if isinstance(obj, str):
        return fn(obj)
    if isinstance(obj, list):
        return [walk(x, fn) for x in obj]
    if isinstance(obj, dict):
        return {k: walk(v, fn) for k, v in obj.items()}
    return obj


def rep(old, new, n=1, who=''):
    """Replace old with new across every string; assert the hit count."""
    global R
    hits = 0

    def fn(s):
        nonlocal hits
        c = s.count(old)
        if c:
            hits += c
            return s.replace(old, new)
        return s
    R = walk(R, fn)
    assert hits == n, f'{who}: {old[:70]!r} hit {hits} times, expected {n}'
    applied.append(who or old[:50])


def judge(scope, lens_prefix):
    for j in R['judged']:
        if j['scope'] == scope:
            for v in j['verdicts']:
                if v['lens'].lower().startswith(lens_prefix):
                    return v
    raise SystemExit(f'no judge {scope} {lens_prefix}')


# ---------------------------------------------------------------- numbers lens
# S1: the scope 2 arithmetic judge dropped the one-in-ten quarantine the
# scopes apply to reads; its gate sums were wrong and its verdict leaned on it.
v = judge(2, 'arithmetic')
a = v['arithmetic']
i0 = a.index('THE GATE SUM DOES NOT RECOMPUTE.')
i1 = a.index('9.9 give 901.') + len('9.9 give 901.')
v['arithmetic'] = (a[:i0] + 'THE GATE SUM RECOMPUTES. The scope states reads at 21 a day with one in ten '
                   'quarantined (the arithmetic it cites: 13 x 21 x 0.9 = 246) plus 38 kept cards a day. '
                   '38 x 13 = 494 and 317 + 246 + 494 = 1,057 both hold, and twelve days give '
                   '317 + 227 + 456 = 1,000 as the scope says (python3: 317 + 12 x 21 x 0.9 + 12 x 38 = 999.8). '
                   'The sum matches the rate beside it. Under the build\'s own quiet rate the gate still misses: '
                   '10.7 data days give 317 + 202 + 407 = 926; 9.9 give 317 + 187 + 376 = 880.' + a[i1:])
applied.append('S1 gate passage')
rep('a rate whose own sum is wrong', 'a writing rate nobody has measured', 1, 'S1 verdict')
rep('about 948, not 1,057', 'about 926, not 1,057', 1, 'S1 missing (2)')
m = v['what_is_missing']
i0 = m.index('(3) A reads rate that matches its own sum')
i1 = m.index('(4) A measured pace')
m = m[:i0] + m[i1:]
for old_n, new_n in ((4, 3), (5, 4), (6, 5), (7, 6)):
    assert m.count(f'({old_n}) ') == 1, f'S1 renumber ({old_n})'
    m = m.replace(f'({old_n}) ', f'({new_n}) ')
v['what_is_missing'] = m
applied.append('S1 missing (3) deleted, renumbered')
rep('about 948 with the stated rates (or 901 at 9.9 days)', 'about 926 with the stated rates (or 880 at 9.9 days)', 1, 'S1 change a')
rep('roughly 900 to 950', 'roughly 880 to 925', 1, 'S1 change b')
rep('on a sum that needs zero quiet days and a reads rate the scope itself misstates',
    'on a sum that needs zero quiet days and a writing rate nobody has measured', 1, 'S1 change c')

# S2: the scope 2 "what he would hate" judge counted commit days on a shallow clone.
rep('`git log --since=2026-08-06 --format=%ad --date=short | sort -u | wc -l` = 16 commit days against 92 calendar days (08-06 to 11-05, computed by python3)',
    '36 commit days against 91 calendar days (08-06 to 11-05, by the GitHub API commits listing for this branch; the clone is shallow and its history starts 08-28, so `git log --since=2026-08-06` counts only 16 of them)', 1, 'S2 a')
rep('`python3 -c "print(round(16/92*14,2))"` = 2.43 working days, not 9.9',
    '`python3 -c "print(round(36/91*14,2))"` = 5.54 working days, not 9.9', 1, 'S2 b')
rep('9.75 build days against about 2.4 measured working days in practice',
    '9.75 build days against about 5.5 measured working days in practice', 1, 'S2 c')

# S3: the scope 3 "what he would hate" judge, same shallow-clone undercount.
rep('`--since=2026-08-24 --until=2026-10-19` gives 15 commit days of 56 calendar days',
    '`--since=2026-08-24 --until=2026-10-19` gives 19 commit days of 56 calendar days (08-24 to 10-18, counted from the GitHub API; the local clone is shallow and starts at 42fcdcf on 08-28, so `git log` alone under-counts it as 15)', 1, 'S3')

# S4: "20 to 40 commits on a working day" was the top of the range, not the pace.
rep('with 20 to 40 commits on a working day',
    'with a median of 9 commits on a working day (1 to 40 across the 33 working days; 7 reached 20 or more, all of them in the 08-06 to 08-21 period, and every working day of the gameplay rebuild, 08-22 to 09-14, had between 1 and 19)', 1, 'S4')

# S5: seven branch commits touch docs/play, changing five files there.
rep('The branch commits (five of which touch docs/play; the status board counts them every build)',
    'The branch commits (seven of which touch docs/play, changing five files there; the status board counts both every build)', 1, 'S5')

# S6: 31 rows blocked on Aaron, not 34.
rep('lists 34 rows on his desk',
    'lists 31 rows on his desk across every list (17 of them on the two active lists per `python3 tools/list.py`)', 1, 'S6')

# S7: eight of the thirteen lag samples are same-day, not nine.
rep('mean 0.6 days, 9 of 13 same day', 'mean 8/13 = 0.6 days, 8 of 13 same day', 1, 'S7 judge')
rep('9 of 13 built the same calendar day', '8 of 13 built the same calendar day', 1, 'S7 note')

# S8: effort three double-counted the two block-A cards.
for p in R['bank']['projections_14_days']:
    if p['dealable_by_day_14'] == 1114:
        p['dealable_by_day_14'] = 1110
        applied.append('S8 cell 1114 -> 1110')
rep('317 + 261 + 532 = 1,110, rounded with the 2 block-A cards to 1,114; the 158-page mining of effort two is on top and not counted here.',
    '317 + 261 + 532 = 1,110; the 2 block-A cards are already inside the 290 readable cards behind the 261, so they are not added again; the 158-page mining of effort two is on top and not counted here.', 1, 'S8 sentence')
rep('day 14 lands near 1,114 (effort three)', 'day 14 lands near 1,110 (effort three)', 1, 'S8 rule A')

# S9: scope 3's live bugs sum to 10.25 days over 14 rows.
rep('15.25 days of named rows plus 9.25 of live bugs', '15.25 days of named rows plus 10.25 of live bugs', 1, 'S9 risk')
rep('the 15 live-bug rows (9.25 days)', 'the 14 live-bug rows (10.25 days)', 1, 'S9 judge')

# S10: the "would start day N" labels after row 232 in scope 1 ran a day early;
# scope 3's row 27 a day early; one judge quoted the wrong day for row 29.
days1 = {232: 23, 231: 24, 235: 24, 226: 24, 41: 25, 126: 25, 27: 25, 130: 25, 225: 26,
         29: 27, 30: 28, 25: 29, 26: 30, 131: 31, 132: 32, 209: 33}
for sc in R['composed']['scopes']:
    for s in sc['ships']:
        if sc['number'] == 1 and s['row'] in days1:
            new = re.sub(r'would start day \d+', f'would start day {days1[s["row"]]}', s['day_of_14'], count=1)
            assert new != s['day_of_14'] or f'day {days1[s["row"]]}' in s['day_of_14'], f'S10 row {s["row"]}'
            s['day_of_14'] = new
        if sc['number'] == 3 and s['row'] == 27:
            assert 'would start day 17' in s['day_of_14'], 'S10 scope 3 row 27'
            s['day_of_14'] = s['day_of_14'].replace('would start day 17', 'would start day 18')
applied.append('S10 day labels')
rep('TODO.md line 130, day 26', 'TODO.md line 130, day 27', 1, 'S10 judge quote')

# The seven findings the cap left unrefuted, checked by hand:
# D1: 09-15 to 11-05 is 51 days, 49 of them without a commit.
rep('From 2026-09-15 to today (2026-11-05) is 52 calendar days', 'From 2026-09-15 to today (2026-11-05) is 51 calendar days', 1, 'D1 a')
rep('so 50 of the 52 days have no commit', 'so 49 of the 51 days have no commit (10-09 and 10-18 are the two that do)', 1, 'D1 b')
rep('The recent quiet rate is 50 of 52 days; at that rate 12 days hold 0.46 working days',
    'The recent quiet rate is 49 of 51 days; at that rate 12 days hold 0.47 working days', 1, 'D1 c')
# D3: thirteen data days at the quiet rate are 10.7, not 10.9.
rep('10.9 data days x 21 x 0.9 = 206 passes, 317 + 206 = 523', '10.7 data days x 21 x 0.9 = 203 passes, 317 + 203 = 520', 1, 'D3 a')
rep('317 + about 206 = about 523 on 10.9 data days', '317 + about 203 = about 520 on 10.7 data days', 1, 'D3 b')
# D5, D6: V0 line numbers after the 11-05 edit.
rep('V0.md:2014 row B13', 'V0.md:2013 row B13', 1, 'D5 a')
rep('shape ruled 08-17, V0.md:2014', 'shape ruled 08-17, V0.md:2013', 1, 'D5 b')
rep('Lines 229-231:', 'Lines 230-232:', 1, 'D6')
# D7: scope 2 asks for five rulings on day 1, not "nothing but the pick and the bank rule".
rep('scope 2 asks him for nothing but the scope pick and the bank rule, ships four of the six 27-rows',
    'scope 2 asks him for five rulings on day 1 (the scope pick, the date, the bank rule, dealable-when-written, and the link without B13 and B14) and none mid-fortnight, ships four of the six 27-rows', 1, 'D7')

json.dump(R, open(P, 'w'), indent=1, ensure_ascii=False)
print(f'{len(applied)} fixes applied:', ', '.join(applied))
