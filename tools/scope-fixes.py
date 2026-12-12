#!/usr/bin/env python3
"""Apply the skeptics' survivors to the scope cut's result.json, in place.

usage: python3 tools/scope-fixes.py design/scope-cut-2026-11-05/result.json <block>
  block = numbers   (the numbers lens, applied 12-11)
          lenses    (his words, the rows, the arithmetic, the language law, applied 12-12)

Every fix is a literal replacement inside the readers' own text, asserted to
hit exactly as many times as expected, so the record shows what the skeptics
changed and nothing else. Each block runs once; a second run fails its
asserts because the old words are gone. The findings themselves are in the
same directory's skeptics-<lens>.json files.
"""
import json, re, sys

P = sys.argv[1]
BLOCK = sys.argv[2] if len(sys.argv) > 2 else 'lenses'
R = json.load(open(P))
applied = []


def walk(obj, fn):
    if isinstance(obj, str):
        return fn(obj)
    if isinstance(obj, list):
        return [walk(x, fn) for x in obj]
    if isinstance(obj, dict):
        return {k: walk(v, fn) for k, v in obj.items()}
    return obj


def rep(old, new, n=1, who=''):
    """Replace old with new across every string value; assert the hit count
    (n=None means at least one)."""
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
    assert (hits >= 1) if n is None else (hits == n), f'{who}: {old[:70]!r} hit {hits} times, expected {n}'
    applied.append(who or old[:50])


def judge(scope, lens_prefix):
    for j in R['judged']:
        if j['scope'] == scope:
            for v in j['verdicts']:
                if v['lens'].lower().startswith(lens_prefix):
                    return v
    raise SystemExit(f'no judge {scope} {lens_prefix}')


def block_numbers():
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
    # S2, S3: two judges counted commit days on a shallow clone.
    rep('`git log --since=2026-08-06 --format=%ad --date=short | sort -u | wc -l` = 16 commit days against 92 calendar days (08-06 to 11-05, computed by python3)',
        '36 commit days against 91 calendar days (08-06 to 11-05, by the GitHub API commits listing for this branch; the clone is shallow and its history starts 08-28, so `git log --since=2026-08-06` counts only 16 of them)', 1, 'S2 a')
    rep('`python3 -c "print(round(16/92*14,2))"` = 2.43 working days, not 9.9',
        '`python3 -c "print(round(36/91*14,2))"` = 5.54 working days, not 9.9', 1, 'S2 b')
    rep('9.75 build days against about 2.4 measured working days in practice',
        '9.75 build days against about 5.5 measured working days in practice', 1, 'S2 c')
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
                s['day_of_14'] = re.sub(r'would start day \d+', f'would start day {days1[s["row"]]}', s['day_of_14'], count=1)
            if sc['number'] == 3 and s['row'] == 27:
                assert 'would start day 17' in s['day_of_14'], 'S10 scope 3 row 27'
                s['day_of_14'] = s['day_of_14'].replace('would start day 17', 'would start day 18')
    applied.append('S10 day labels')
    rep('TODO.md line 130, day 26', 'TODO.md line 130, day 27', 1, 'S10 judge quote')
    # The seven findings the cap left unrefuted, checked by hand:
    rep('From 2026-09-15 to today (2026-11-05) is 52 calendar days', 'From 2026-09-15 to today (2026-11-05) is 51 calendar days', 1, 'D1 a')
    rep('so 50 of the 52 days have no commit', 'so 49 of the 51 days have no commit (10-09 and 10-18 are the two that do)', 1, 'D1 b')
    rep('The recent quiet rate is 50 of 52 days; at that rate 12 days hold 0.46 working days',
        'The recent quiet rate is 49 of 51 days; at that rate 12 days hold 0.47 working days', 1, 'D1 c')
    rep('10.9 data days x 21 x 0.9 = 206 passes, 317 + 206 = 523', '10.7 data days x 21 x 0.9 = 203 passes, 317 + 203 = 520', 1, 'D3 a')
    rep('317 + about 206 = about 523 on 10.9 data days', '317 + about 203 = about 520 on 10.7 data days', 1, 'D3 b')
    rep('V0.md:2014 row B13', 'V0.md:2013 row B13', 1, 'D5 a')
    rep('shape ruled 08-17, V0.md:2014', 'shape ruled 08-17, V0.md:2013', 1, 'D5 b')
    rep('Lines 229-231:', 'Lines 230-232:', 1, 'D6')
    rep('scope 2 asks him for nothing but the scope pick and the bank rule, ships four of the six 27-rows',
        'scope 2 asks him for five rulings on day 1 (the scope pick, the date, the bank rule, dealable-when-written, and the link without B13 and B14) and none mid-fortnight, ships four of the six 27-rows', 1, 'D7')


def block_lenses():
    # ---- his words: quotations the voice pass had rewritten are protected in
    # the builder now (quoted spans keep their words); what remains is wrong
    # attribution inside the readers' own prose.
    rep('(BUILD.md line 3563-3575: Malik, "he just thinks app means go to App Store", "I don\'t have a share button")',
        '(BUILD.md lines 3563-3575: Aaron\'s words about Malik, "he just thinks app means go to App Store", and Malik\'s own, "I don\'t have a share button")', 1, 'W1 Malik')
    rep("Aaron ruled on 08-22, 'A, the symbol; roomy inset; 64px on desktop; spent states approved' (TODO.md row 103 note).",
        "Aaron ruled on 08-22 for A, the symbol, a roomy inset, 64px on desktop and the spent states, as TODO.md's row 103 note records it in its own words (RULED 08-22), not his.", 1, 'W5 HUD ruling')
    rep("It abandons the 1,000 number Aaron ruled twice (08-06 'keep 1,000 and write the gap', 08-07 'the question pool of 1000')",
        "It abandons the 1,000 number Aaron ruled twice (08-06, 'for the 1000 questions, that is for launch so thats NBA and WNBA only', which V0.md:222 records as option 1, keep 1,000 and write the gap; 08-07, 'the question pool of 1000 is at least pretty diverse')", 1, 'W9 rule C')
    # the flag is the state the 09-07 changelog recorded, not a ruling of his
    rep("which is exactly his standing ruling ('Nothing ships live: the flag is off on main's road')",
        "which is how the mock-up was built on 09-07 and how the record keeps it (BUILD.md line 4049, the changelog's own words: 'Nothing ships live: the flag is off on main's road'); Aaron has not ruled on the flag, his 09-07 word was 'let's get the clickable mockup', and row 253 waits on his verdict to lift it", 1, 'W4 flag a')
    rep("It keeps the 1,000 and keeps the mock-up behind its flag (09-07: 'Nothing ships live: the flag is off on main's road'), so neither of those rulings moves.",
        "It keeps the 1,000 as he ruled it, and it leaves the mock-up behind its flag, where it has sat since it was built on 09-07 waiting on his verdict (row 253); the 1,000 is his ruling and does not move, the flag is not a ruling of his, so there is nothing of his to reverse there.", 1, 'W4 flag b')
    rep("keeps both the 1,000 and the mock-up's flag; scopes 1 and 3 reverse the launch bar, the five-stay, the gym and the 1,000, and neither reverses the flag ruling because they ask for the verdict it was waiting on",
        "keeps the 1,000 and leaves the mock-up behind its flag; scopes 1 and 3 reverse the launch bar, the five-stay, the gym and the 1,000, and lift the flag only on the verdict row 253 has waited on since 09-30", 1, 'W4 flag c')
    for x in R['mechanics']['standing_rulings']:
        if x['his_words'].startswith("Row 253: 'Blocked on his verdict on the mock-up as a whole"):
            x['his_words'] = "Not his words but row 253's note: " + x['his_words'][len("Row 253: "):]
            x['ruling'] = ("The possession mock-up (?flow=new, flow.js) stays behind its flag until Aaron's verdict on it as a whole; "
                           "that is the state the 09-07 changelog recorded and row 253 holds, not a ruling of his, and it lifts only on his word.")
            applied.append('W4 flag standing entry')
    # ---- the rows
    rep("Row 238's open questions after the option round: blind or sighted defensive pick, who picks first, the fast-break exception",
        "Row 238's open question after the option round: the fast-break exception, and his pick of the pick screen itself (blind or sighted and who picks first were ruled 09-07: the defense picks first and the offense sees it, DESIGN § 8a)", 1, 'R1 a')
    rep('two rulings in the middle of a 5-day row', 'one ruling in the middle of a 5-day row', 1, 'R1 b')
    rep("it needs an option round and two of Aaron's rulings around day 7, and 231, 235 and 227 shrink only once it is ruled",
        "it needs an option round and his pick around day 7, and 231 and 235 shrink only once it is ruled (row 238's note also names 227's setup half, but 227 shipped 09-08 as row 248 and left the list 10-09)", 1, 'R1 c, R7')
    rep("day 7 (238's option round: blind or sighted, who picks first, fast break)",
        "day 7 (238's option round: the pick screen and the fast-break exception; blind or sighted and who picks first were ruled 09-07)", 1, 'R1 d')
    rep('row 238 still owes an option list, 3-4 options and three rulings by day 7 (blind or sighted pick, who picks first, the fast-break exception), none of which can be sized before he answers',
        'row 238 still owes an option list, 3-4 options and his pick by day 7, plus the fast-break exception (blind or sighted and who picks first were ruled 09-07, DESIGN § 8a), none of which can be sized before he answers', 1, 'R1 e')
    rep('Rides 253; five days and two unruled questions (blind or sighted, who picks first); parked with it.',
        'Rides 253; five days and one unruled question (the fast-break exception; the pick order was ruled 09-07: defense first, seen); parked with it.', 1, 'R1 f')
    rep('and the note says blind or sighted picks are still his.',
        "and the note's 09-06 line still says blind or sighted is his, but he ruled it 09-07 (defense first, seen; DESIGN § 8a), so the row's open question is the fast-break exception.", 1, 'R1 g')
    rep('it leaves exactly one ruling inside the fortnight (the day-1 verdict on the mock-up) instead of three',
        "it leaves two rulings inside the fortnight (the day-1 verdict on the mock-up and the day-3 call on 253's four leftovers) instead of three", 1, 'R1 h, A2')
    # Gate 2 is five open rows of the 27 plus what he pulled in beside them
    rep('Two of the six 27-rows land.', 'Two of the five open 27-rows (16, 15, 17, 19, 21) land, and none of the gym he pulled in beside them.', 1, 'R3 a')
    rep('two of the six 27-rows land', 'two of the five open 27-rows (16, 15, 17, 19, 21) land, and none of the gym he pulled in beside them', 1, 'R3 b')
    rep('ships four of the six 27-rows', 'ships four of the five open 27-rows (16, 15, 17, 19)', 1, 'R3 c')
    rep('Of the six open 27-rows the scope keeps two (16, 15) and cuts 17, 19, 20, 21.',
        'Of the five open 27-rows the scope keeps two (16, 15) and cuts 17, 19 and 21, and cuts the gym (20) he pulled in beside them.', 1, 'R3 d')
    # Method B is retired for local and CPU; online keeps it, so row 209 stays live
    rep('(one action a turn, the mock-up out of its flag, Method B retired)',
        "(one action a turn, the mock-up out of its flag, Method B retired for local and CPU games; online stays on Method B, since row 253's note replaces it for full-court local and CPU only)", 1, 'R4 thesis 1')
    rep('(the mock-up promoted, Method B retired)', '(the mock-up promoted, Method B retired for local and CPU games; online stays on Method B)', 1, 'R4 thesis 3')
    rep('Method B retired, ', 'Method B retired for local and CPU, ', 3, 'R4 items')
    rep('Third, "Method B retired" rides', 'Third, "Method B retired for local and CPU" rides', 1, 'R4 judge quote')
    rep('(may be a dead path once 253 lands)', '(an online bug; still live after 253, which replaces Method B for local and CPU only)', 1, 'R4 209 scope 1')
    rep('would start day 26, and 253 may have made it a dead path', 'would start day 26; still a live online bug after 253, which replaces Method B for local and CPU only', 1, 'R4 209 scope 3')
    rep("; and row 253 retires Method B's ritual, so building this before 253 may fix a dead path",
        '; 253 does not touch it: 253 replaces Method B for full-court local and CPU games and the new engine is offline only, so online keeps Method B and this bug stays live whatever order they land in', 1, 'R4 209 sizing')
    rep('(a live bug in this scope, since Method B stays)', '(a live bug in every scope: online keeps Method B whether or not 253 lands)', 1, 'R4 209 scope 2')
    for r in R['sizing']['rows']:
        if r['n'] == 209:
            r['needs'] = 'nothing'; r['depends_on'] = "the two-peer drop-and-rejoin scenario, which does not exist (row 209's note)"
            applied.append('R4 209 needs')
    # 238's moment is each team's first offense and first defense (his 09-06 correction)
    rep('Pick your play once after the jump ball, timeouts to change it: option list, 3-4 options, his pick, the build with gates',
        "Pick your play once, at each team's first offense and first defense (his 09-06 correction), an offense timeout to change it: option list, 3-4 options, his pick, the build with gates", 1, 'R5 a')
    rep('Pick your play once after the jump ball, timeouts to change it',
        "Pick your play once, at each team's first offense and first defense (his 09-06 correction), an offense timeout to change it", 1, 'R5 b')
    # 226: the half he had to ask for twice was the jump ball, shipped as 249
    rep('the toss-up 15-second limit he "had to say twice" (TODO.md:87 row 226)',
        "the toss-up's 15-second limit (TODO.md:87 row 226), the half still open after the jump-ball limit, which he had to ask for twice (09-05 and 09-08) and which shipped 09-08 as row 249", 1, 'R6')
    # the heat sound is the one part-done mark, not a not-started one
    rep('TV/couch mode, player skills, in-game chat, trash talk, and the heat sound.',
        'TV/couch mode, player skills, in-game chat and trash talk (the eleventh unchecked mark, retire the online access code, is not owed work). The one part-done item is the heat sound: the bar, the abilities and the popup ship; the sound does not exist.', 1, 'R8')
    rep('TODO.md lines 125-129 and 146-147 carry the same catch', 'TODO.md lines 125, 127-129 and 146-147 carry the same catch', 1, 'R dropped a')
    rep('TODO.md lines 125-129 record what happened', 'TODO.md lines 125, 127-129 and 146-147 record what happened', 1, 'R dropped b')
    # ---- the arithmetic
    notes = {0: "only if writing from the season spine's Tier 1 facts lands about 40 stamped cards a day, a rate nobody has measured; reads alone reach about 578, 607 at most",
             1: 'for N at or below about 600, if the pre-1950 sources for the 1930s and nba-1940s eras are found in the fortnight',
             2: 'by reads alone, 578 expected and 607 at most, with the era spread still thin',
             3: 'if a source for the 1930s and nba-1940s cards (7 of the 19 needed) is found; the other 12 come from the season spine'}
    for i, o in enumerate(R['bank']['rule_options']):
        o['reachable_note'] = notes[i]
    applied.append('A3 rule notes')
    rep('12 build days (day 2 to day 14 after the day-1 verdict)', '12 build days (day 2 to day 13, after the day-1 verdict and before the day-14 merge)', 1, 'A dropped a')
    rep('asks him for four rulings in the fortnight, including a day-1 verdict on the mock-up',
        "asks him for three rulings inside the fortnight after the day-1 pick (the mock-up verdict on day 1, 253's leftovers on day 3, 238's option round on day 7)", 1, 'A dropped b')
    rep("The scope says 238 'overruns by a quarter day'; it is 0.35", 'The scope says 238 overruns by about a third of a day; it is 0.35', 1, 'A dropped c0')
    rep('238 overruns by a quarter day', '238 overruns by about a third of a day (10.25 against 9.9)', 1, 'A dropped c')
    rep('row 15 overrunning by a quarter day', 'row 15 overrunning by about a third of a day', 1, 'A dropped d')
    rep('roughly 19 to 40 new pre-1980 cards in total', 'roughly 19 today, rising to about 43 at N near 600', 1, 'A dropped e')
    # ---- the language law
    rep('He names N at or below about 560 and keeps', 'He names N at or below about 560, keeping', 1, 'L10 a')
    rep('Aaron names a smaller floor and keeps', 'Aaron names a smaller floor, keeping', 1, 'L10 b')
    rep('then Claude verifies', 'then I verify', 1, 'L first person a')
    rep('Claude never sends anything to the twenty.', 'I never send anything to the twenty.', 1, 'L first person b')
    rep('the whole fortnight hinges on his day-1 verdict', 'the fortnight hinges on his day-1 verdict', 1, 'L whole a')
    rep('and the whole thing resting on a day-1', 'and all of it resting on a day-1', 1, 'L whole b')
    # field names of the measurement file that leaked into prose (a key is
    # never touched: rep walks values only); a name that never leaked is fine
    for old, new in (('gate1_rule', 'bank rule'), ('rulings_needed', 'rulings it needs'), ('day_of_14', 'day column'), ('cut_to_list3', 'cut list')):
        try:
            rep(old, new, None, f'L field {old}')
        except AssertionError:
            pass
    # the readers' notes about the harness and about commits landing during the run
    s = R['throughput']['silence']
    i0 = s.index('One thing to say plainly:')
    R['throughput']['silence'] = s[:i0] + 'Every number above is from HEAD 7262864 and the committed record; the 11-05 commits that filed the missed date and this measurement landed after this report ran.'
    applied.append('L harness note in silence')
    rep("(two commits dated 11-05 are this workflow's)", "(two commits dated 11-05 filed the missed date and this measurement's home)", 1, 'L harness a')
    rep('landed from other steps of this workflow during the run.', "landed later that day: the filing of the missed date and this measurement's home.", 1, 'L harness b')
    rep("2 on 11-05 (this workflow's own commits b2171d8 and 2a8a356; HEAD is now 2a8a356, not 7262864)", "2 on 11-05 (b2171d8 and 2a8a356, the filing of the missed date and this measurement's home)", 1, 'L harness c')
    rep('were added by other steps of this workflow after the task text was written; nothing here was edited by this step.)',
        "the filing of the missed date and this measurement's home, landed after this verdict's brief was written.)", 1, 'L harness d')
    rep('So the branch HEAD today is 2a8a356, one step past the 7262864 the task named;', 'So the branch HEAD when this report ran was 2a8a356, two commits past the 7262864 of 10-18;', 1, 'L harness e')
    rep('Note HEAD is now 2a8a356, not the 7262864 the task named:', 'HEAD when this verdict ran was 2a8a356, two commits past the 7262864 of 10-18:', 1, 'L harness f')


{'numbers': block_numbers, 'lenses': block_lenses}[BLOCK]()
json.dump(R, open(P, 'w'), indent=1, ensure_ascii=False)
print(f'{BLOCK}: {len(applied)} fixes applied:', ', '.join(applied))
