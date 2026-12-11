// One skeptic lens over the fourteen-day scope board, then one refuter per
// finding. Run once per lens (args: {lens: 'numbers'|'words'|'rows'|'arithmetic'|'language'})
// so a container restart loses at most one lens; each result is committed to
// design/scope-cut-2026-11-05/skeptics-<lens>.json the moment it lands.
export const meta = {
  name: 'scope-board-skeptic',
  description: 'One skeptic lens reads the fourteen-day scope board against the repo; one refuter per finding; only survivors are applied',
  phases: [
    { title: 'Read', detail: 'one lens, reporting only what is false, inconsistent, or breaks the house law' },
    { title: 'Refute', detail: 'one refuter per finding, default refuted when uncertain' },
  ],
}

const PAGE = '/home/user/ball-knowledge/design/scope-cut-2026-11-05/scope-board.txt'
const COMMON = `You are working read-only in the Ball Knowledge repo at /home/user/ball-knowledge (branch claude/locked-brief-build-078n10). Today is 2026-12-11. Aaron, the owner, ruled a November 1 launch on 10-18; the date passed with no ruling, no cut and no launch, and nothing has shipped since 10-18 (the 11-05 commits are the filing of that fact and this measurement). A page called "The Fourteen-Day Cut", built 11-05, speaks to him as "you" and asks him to rule the scope, the bank rule and a new date. Its text dump is at ${PAGE} (Read it in full; line numbers in the dump are what you cite as "where"). The page's measurement reports were written 11-05 by readers who ran commands; the page re-voiced them to the second person. Numbers that move with the calendar (days past the date, commits ahead of main) are measured at build time, so judge them as of 11-05 and report only a number that was wrong on 11-05. Do NOT edit any file; read-only commands only (git log, git show, grep, sed, python3 tools/list.py, python3 tools/gate-blockers.py, python3 tools/diversity.py). Report ONLY what is false, internally inconsistent, misattributed, or against the house law (no em dashes; no "that's the whole X" phrasing; the page must speak to Aaron as "you" with verbs that agree; nothing on the page may ship or decide for him; no model names). Do not report style preferences. Every finding quotes the page's exact words, states the problem, gives the command and output that proves it, and gives the corrected wording. Plain English, no em dashes anywhere in your output. Your final text IS the data: return the structured output only.`

const FINDINGS = { type: 'object', properties: {
  findings: { type: 'array', items: { type: 'object', properties: {
    severity: { type: 'string', enum: ['high', 'medium', 'low'] },
    where: { type: 'string', description: 'dump line number and the section or card' },
    claim: { type: 'string', description: 'the page words, verbatim' },
    problem: { type: 'string' },
    evidence: { type: 'string', description: 'the command you ran and its output' },
    fix: { type: 'string', description: 'the corrected wording or number' } },
    required: ['severity', 'where', 'claim', 'problem', 'evidence', 'fix'] } },
  checked: { type: 'string', description: 'what you checked, how many claims, how many held' },
}, required: ['findings', 'checked'] }

const VERDICT = { type: 'object', properties: {
  refuted: { type: 'boolean' }, reason: { type: 'string' },
  corrected_fix: { type: 'string', description: 'the fix as it should be applied, or empty if refuted' } },
  required: ['refuted', 'reason', 'corrected_fix'] }

const LENSES = {
  numbers: `LENS: numbers and commands. Every number on the page that is tied to a command, a count or a measurement (dealable, ceiling, readable, in scope, rows sized, build days, rows per ship day, ship days, quiet days, the ruling-lag median and sample count, the 27 done/part/not started, diversity dimensions passing, the thin-era counts, cards short, untagged, line numbers such as V0.md:2164 or TODO.md:99, commit hashes, dates). Re-run the command the page names or the obvious one and compare. Report every number that does not reproduce, with the command and both values. The repo clone is shallow (history starts 08-28): a claim that depends on earlier git history is unverifiable; say so only if the page states it as measured.`,
  words: `LENS: his words and the sources. Every quotation on the page attributed to Aaron (in quotes, often with a date and a file such as V0, TODO.md, BUILD.md) and every quotation attributed to a document with a line number: grep the repo for the exact phrase (grep -rn -F with a distinctive fragment across V0.md TODO.md BUILD.md MAKING.md LEGAL.md DESIGN.md CLAUDE.md PLACES.md). Report misquotes (words changed, dropped or added inside quotation marks beyond an ellipsis), wrong dates, wrong files or line numbers that drifted by more than a few lines, words presented as his that are the docs' own prose about him, and his words presented as the docs'. The page converted "his" to "your" and "Aaron" to "you" in the readers' prose; inside quotation marks his own words must still be verbatim.`,
  rows: `LENS: the rows. Every row number on the page (#NNN, row NNN) with the item, size, what it needs, its state and the claims about it: compare against TODO.md (python3 tools/list.py build for list 1 in ruled order with notes; grep -n '^| NNN |' TODO.md for any row; python3 tools/list.py --yours for what waits on Aaron). Report: a row whose item on the page is not that row; a row said to need his ruling whose note says RULED and names no open question; a row said open or on list 1 that is not on list 1 (shipped, scrapped, or on another list); a row said to depend on another that the note contradicts; a row on list 1 that the sizing table at the bottom omits or double counts (the page says how many rows were sized: check the count against list 1 minus row 255); a row the page cuts whose note says it is already done; claims such as "ruled yes 08-11" about rows 15, 16, 20, 21, 161, 253, 239, 238 checked against the notes.`,
  arithmetic: `LENS: arithmetic and internal consistency. Recompute every sum on the page: each scope's build days from its listed rows (placed inside the fourteen days plus falls past), the "placed" and "fall past" totals in each card's strip, the stat strip, the by-kind table against the row table (rows and days per kind must sum to the stated count and total), the "what the row needs first" table, the pick's day sums (9.25 against 9.9; the 42 and 60 and 110 and 156), the working-days derivation from the quiet rate (7 of 40), the dealable projections, 1,000 minus the dealable count, the 27 split, the verdict line (how many verdicts, how many fit, the scores) against the judges' own text under each card. Also report contradictions between a scope's thesis and its own table, between the differences paragraph and the cards, between the day plans and the rulings-needed days, and any sentence that states two different numbers for the same thing.`,
  language: `LENS: language and the house law. Read every line. Report: any em dash or en dash (U+2014, U+2013) anywhere; "that's the whole X", "is the whole X", "the whole X" used as a flourish; any remaining third person about Aaron (he, his, him, Aaron) outside his own quoted words; verb disagreement after "you" (you rules, you has, you is, you was, you hates and the like); "You" used where the sentence is quoting Aaron talking to Claude so the meaning flipped; a pronoun that was re-voiced to "you" or "your" but refers to someone else (Malik, a tester, a friend); model names or AI identifiers; any sentence where the page grades its own work instead of stating what is true; any place the page says something is shipped, reordered or decided when nothing has been (the law: nothing ships or moves until he picks); "November 1" used as if it were still ahead; the copy-out line and the three rulings (scope, bank rule, date) must make sense together; a date given without enough to place it; duplicated sentences; broken numbering. Give exact replacement wording.`,
}

const lens = args && args.lens
if (!lens || !LENSES[lens]) throw new Error('args.lens must be one of ' + Object.keys(LENSES).join(', '))
const CAP = 10

phase('Read')
const r = await agent(`${COMMON}\n\n${LENSES[lens]}`, { label: `read:${lens}`, phase: 'Read', schema: FINDINGS, effort: 'high' })
if (!r) { log(`lens ${lens}: no result`); return { lens, findings: [], checked: 'no result', survivors: [], refuted: [], dropped: [] } }
const order = { high: 0, medium: 1, low: 2 }
const sorted = r.findings.slice().sort((a, b) => order[a.severity] - order[b.severity])
const kept = sorted.slice(0, CAP)
if (sorted.length > CAP) log(`lens ${lens}: ${sorted.length} findings, refuting the ${CAP} most severe, ${sorted.length - CAP} dropped (listed in the result)`)
log(`lens ${lens}: ${r.findings.length} findings. ${r.checked.slice(0, 160)}`)

phase('Refute')
const verdicts = await parallel(kept.map((f, i) => () =>
  agent(`${COMMON}\n\nA skeptic reported this finding about the page. Try to REFUTE it: re-run the evidence yourself, read the page line it cites and the repo. Default to refuted=true if you cannot confirm it. If it holds but the proposed fix is wrong or incomplete, keep it and write the corrected fix. A finding that is a style preference, not a falsehood, inconsistency or law breach, is refuted.\nFINDING: ${JSON.stringify(f)}`,
    { label: `refute:${lens}:${i + 1}`, phase: 'Refute', schema: VERDICT, effort: 'high' })))
const judged = kept.map((f, i) => ({ ...f, verdict: verdicts[i] }))
const survivors = judged.filter(x => x.verdict && !x.verdict.refuted)
log(`lens ${lens}: ${survivors.length} of ${kept.length} survive`)
return { lens, checked: r.checked, survivors, refuted: judged.filter(x => !x.verdict || x.verdict.refuted), dropped: sorted.slice(CAP) }
