# PLACES — where everything about Ball Knowledge lives

One page instead of a bookmark folder. If a service, login, or link matters to
this build, it belongs here. (Keep this updated when anything new joins the
stack.)

---

## 🏀 The game itself

| What | Where |
|---|---|
| **THE GAME (live)** | https://bk-ballknowledge.com/play/ |
| **THE TAPE — the data browser** | https://bk-ballknowledge.com/tape/ (unlisted, not private: noindex keeps it out of search, anyone with the path can open it. Spreadsheet export is passcode-gated; the tables themselves are public because the game fetches them.) |
| **COMING SOON — the link to share** | https://bk-ballknowledge.com/soon/ — **LIVE**, verified 2026-08-06 (served HTML byte-identical to the repo file). No link into the game; shares with a custom card (`share-soon.jpg`, 1200×630). The game's own painted arena behind it and one track, Ketsa's "Grounded", on a tap. |
| Front door / landing page | https://bk-ballknowledge.com — **the coming-soon page, swapped 2026-08-11 on Aaron's word ("Swap the front door")**. The old alpha door moved to <https://bk-ballknowledge.com/alpha/> (noindex, still one button into the game), and `/soon/` still serves for every link already shared. All three verified headless: every asset 200 on root, /alpha/ and /soon/. |
| Old URL (auto-redirects) | https://aselkridge.github.io/ball-knowledge/ |

Live = whatever is on the `main` branch, `docs/` folder. GitHub Pages deploys
it automatically ~30–60s after a push to main.

**Playing a FEATURE BRANCH before it merges** (Aaron, on his own phone, no
terminal): Pages only serves `main`, so a branch build has no URL of its
own. Fix: `https://raw.githack.com/aselkridge/ball-knowledge/<branch>/docs/play/`
— a free static proxy that serves any branch's raw files with real
content-types, verified working 2026-08-29. Use `raw.githack.com` (not
`rawcdn.githack.com`) while a branch is still being pushed to: raw is
uncached, so a refresh always shows the latest commit; rawcdn caches ~1
day, which is wrong mid-build. Works for Local VS and CPU play with no
server; live online multiplayer still needs the relay server running.
Current build: <https://raw.githack.com/aselkridge/ball-knowledge/claude/locked-brief-build-078n10/docs/play/>.

## 🗄️ Code — GitHub

| What | Where |
|---|---|
| Repo | https://github.com/aselkridge/ball-knowledge |
| Pages settings (domain + HTTPS) | https://github.com/aselkridge/ball-knowledge/settings/pages |

- `main` is LIVE. Work happens on a session branch and merges to main to ship.
- `docs/CNAME` holds the custom domain — GitHub manages it, don't delete it.

## 🖧 Server — Render (the online-play relay)

| What | Where |
|---|---|
| Dashboard | https://dashboard.render.com |
| Health check | https://ball-knowledge-rvbb.onrender.com/health |

- The relay runs rooms, friend codes, reconnects, and **THE GUEST LIST**.
- **Access codes live here**: service → Environment → `BK_ACCESS`
  (comma-separated codes; change the value to rotate — old codes die on the
  restart, ~1 minute). `/health` shows `"gate":true` when the list is on.
- Auto-deploys `server/` from the repo's main branch.
- Free tier: it naps between games — the game wakes it politely (Phase 1.5),
  nothing to manage.

## 🌐 Domain — Namecheap

| What | Where |
|---|---|
| Registrar dashboard | https://www.namecheap.com → Domain List → `bk-ballknowledge.com` → Manage |

- DNS lives under **Advanced DNS**: four `A` records `@` →
  `185.199.108.153 / .109. / .110. / .111.153` plus `CNAME www` →
  `aselkridge.github.io`. That's the whole config — don't add extras.
- Renews yearly. SSL is NOT bought here — GitHub Pages provides HTTPS free.

## 🎨 Art pipeline

| What | Where |
|---|---|
| Image generation | https://firefly.adobe.com/generate/image |
| **Generator settings per model (read this BEFORE pasting any prompt)** | `ART_PROMPTS.md` § the generator settings map |
| Prompts · courts and floors | `design/COURT-SKINS.md` in this repo |
| Prompts · the walkable places, career stages, cutscenes, shop | `design/PLACES-ART-BRIEF.md` |
| Drive — the Firefly settings panels these were read from | https://drive.google.com/drive/u/0/folders/1VXH3nUv04-eRYAO_ist_DJoX-v3TaQ6E |
| Drive — floors (round 2) | https://drive.google.com/drive/u/0/folders/1an6mxPvjMBH3wSVl6scKYXfF1W4XXOdf |
| Drive — court scenes (round 3, the 43) | https://drive.google.com/drive/u/0/folders/198nOhTLGaB8E5M8HLtncUKZ4PNRP-WFU |
| Committed game art | `docs/play/assets/courts/` |
| Unused candidates (banked, never lose art) | `design/art-bank/` |

Workflow: prompts from COURT-SKINS.md → Firefly → a shared Drive folder →
Claude pulls, composites in-engine, you pick → winners get committed.

## 🤖 Claude (the co-builder)

| What | Where |
|---|---|
| Claude Code sessions | https://claude.ai/code |
| This build's session (pinned 08-06; sessions roll, `git log` is the real index) | https://claude.ai/code/session_01R7grX6ywtAGtN8myw22kyx |
| Court-picker mockup (artifact) | https://claude.ai/code/artifact/54966040-773f-4e0b-9363-5f9f79e3bd86 |

Every commit's message ends with a session link — `git log` is the index of
which chat built what.

## 📚 The knowledge docs (in this repo)

**This table is the map, so it has to list every home.** It listed four of
them until 2026-08-17, which made it useless for its one job.
CLAUDE.md's sources-of-truth table is the authority; this repeats it with links.

| Doc | What it holds |
|---|---|
| `CLAUDE.md` | how we work · the standing rules · the sources-of-truth map |
| `V0.md` | **THE PLAN.** The two paths to the twenty. Query it with `python3 tools/next.py`, never by reading |
| `DESIGN.md` | the ruleset and every locked design decision, including what the brand marks mean |
| `BUILD.md` | build log, roadmap, changelog, the session records, Aaron's open action items in § 5 |
| `TABLES.md` | the data structure: tables, keys, joins |
| `DEEPRESEARCH_KNOWLEDGE.md` | the research-run playbook (5 run types, honesty rules, the injection protocol) |
| `RESEARCH-BACKLOG.md` | the research and verification queue |
| `LEGAL.md` | legal findings and open legal questions (added 08-15) |
| `AI-LEARNINGS.md` | Aaron's portable lessons about working with an AI system |
| `MAKING.md` | the build diary: what went wrong, what it cost, how it felt |
| `ART_PROMPTS.md` | the generator settings map + the logo and brand prompt round |
| `design/PLACES-ART-BRIEF.md` | the walkable places: gym, room, town, career stages, cutscenes, shop |
| `design/COURT-SKINS.md` | the court/art system: prompts, standards, verdicts |
| `design/SOUND-SHEET.md` | crowd beds, announcer barks, chants, the VS stinger (added 08-16) |
| `design/vs-stinger-takes.js` | the four alternative VS stinger takes, runnable |
| `PLACES.md` | this file |

## 📊 The Build Status Board

Exhaustive status report — built / in progress / left / research queue / your
actions / scheduled runs, with a technical AND a plain-language line on every
item. **One fixed format**, regenerated via the `status-board` skill.

| What | Where |
|---|---|
| **Live board** | https://claude.ai/code/artifact/89cb5a79-9c6d-4b3b-8842-b5954f5ceaec |
| What is on it | Harvested from the docs at build time: every row of TODO.md (the plan, since 09-30) plus V0, BUILD, RESEARCH-BACKLOG, DESIGN and TABLES (the item total is on the masthead, recomputed every build). The two gates and the scoreboard are recomputed by the build (the bank, the 27, the branch, what waits on Aaron). Right now, your desk, the roadmap, everything owed, the research queue, guides, done, glossary. Collapsible and filterable. |
| The list | `tools/status-board/harvest.py` — reads TODO.md and the docs. **Add items to TODO.md (or their home doc), never to the board.** |
| The words | `tools/status-board/render.py` — the curated blocks and the HTML |
| The look | `tools/status-board/template-v3.html` |
| Build script | `python3 tools/status-board/build.py` (fails if the page renders fewer rows than the harvest found) |
| Format standard | `.claude/skills/status-board/SKILL.md` |
| Archived v1 board | https://claude.ai/code/artifact/e1b36228-8718-48b9-a5cb-5b5676348bf8 — frozen 2026-08-06 with the gate-flip content, the last state it was published in. Aaron: *"archive the old one dont delete or rewrite."* Never republish over this url. Files: `tools/status-board/*-ARCHIVED-2026-08-06.html` |

Ask for "a status report" / "where are we" and it regenerates to the SAME URL.

### FOR THE LAWYER FRIEND

Aaron, 2026-08-07: *"I also have a lawyer friend, if I come to him with a
questions and a document to read to give me information, what can I give him."*

| What | Where |
|---|---|
| **The brief** | https://claude.ai/code/artifact/d44c2d83-6fa0-451a-8bf6-8022c939d0c4 |
| Build script | `python3 tools/lawyer-brief.py <out.html>` — **pulls every quote out of `research-v29b-licensing.json` and fails if a document it expects is missing.** Nothing is retyped; hand-transcribing a licence clause into a document meant for a lawyer is the error this repo keeps writing rules about. |
| Shape | Project facts · **7 questions ranked so the first two matter most** · what we already checked so he does not repeat it · every referenced clause verbatim with URL and read date |
| **ONE THING AARON MUST EDIT BEFORE SENDING** | The "Who runs it" row says `[AARON: add your state]`. Right of publicity varies enormously by state and question 5 cannot be answered without it. |
| Design note | Deliberately NOT the game's look: system serif, print stylesheet, sober. The audience is a professional doing a favour who may print and annotate it. Matching the treatment to the reader beats matching it to the other pages. |
| Caveat carried on its face | Not legal advice, not a request to act as counsel, and the quotes have not yet been re-read at their URLs (V42). |

### PENDING LETTERS — written, not sent

| Letter | File | Status |
|---|---|---|
| Black Fives Foundation, about the trademark | `BLACKFIVES-OUTREACH.md` | draft, Aaron sends. **Out of V0 scope** by his own call |
| Sports Reference, about the AI clause | `SPORTSREF-OUTREACH.md` | draft, Aaron sends. Ruled option C on 08-07. **63% of dealable cards cite them**, so this is the highest-value letter in the project |

### INSTALL GUIDE — the one to send the twenty

Aaron, 2026-08-07: *"Can you provide an instructions doc I can share with
people on how to do it and how to access shortcuts, etc."* Written for friends,
not developers: no jargon, no em dashes, fifteen seconds and four taps.

| What | Where |
|---|---|
| **The guide** | https://claude.ai/code/artifact/7eb29d75-1a3f-4280-b909-cee3f30ca094 |
| Build script | `python3 tools/howto-install.py <out.html>` — fails on an unreplaced placeholder OR on an em dash in the body |
| **It only works once the manifest is on `main`.** | The install metadata is on `claude/locked-brief-build-078n10` as of 08-07. Sending the guide before that merge means Android gets the degraded "add a bookmark" flow and the Daily 5 shortcut does not exist. iPhone steps work today. |
| The honest limit it documents | iOS does not support manifest shortcuts for home-screen web apps, so the Daily 5 long-press is Android only. The guide gives iPhone owners the real workaround instead: add `?go=daily` as its own second icon and rename it. |
| If it should live on the site instead | It is a standalone page with everything inlined, so dropping it at `docs/install/index.html` is a copy and a commit. Aaron's call. |

### THE ORDER, TWO TRACKS — the short one you open daily

The board is the whole project. **This is just the queue**: everything left
before the twenty friends, in the order to do it, data on one side and build on
the other. Aaron, 2026-08-07: *"Can you put those tracks in an artifact please
so it's referenceable lol."*

| What | Where |
|---|---|
| **The order** | https://claude.ai/code/artifact/2869b7a3-a9b1-4d05-b4e9-5e97deebaaf8 |

### THE PLACES art brief · the prompts, with copy buttons

| What | Where |
|---|---|
| **The brief** | https://claude.ai/code/artifact/1a35a96f-5a7a-46b4-8966-e8197e64e746 |

### THE DOME FAMILY · every buzz-race screen in the picked form

| What | Where |
|---|---|
| **The family** | https://claude.ai/code/artifact/15f0790d-46c6-49e4-a038-f9650c4dc1a2 |

Seven mocks on the real surfaces (toss-up friend/online/practice, jump
ball friend/online/CPU/practice), all dome, each naming its moment.
Shooter: `dome-family.mjs` in the session scratchpad.

### THE TWO ROADS · flag 3 made legible

| What | Where |
|---|---|
| **The explainer** | https://claude.ai/code/artifact/51c4b455-889b-41a3-b487-15a06b230bd7 |

Friend road vs CPU road step by step in real screenshots; the one open
pick (A: the offer keeps riding the scoreboard pause · B: the CPU road
gets its own How-it-works card).

### THE BUZZER BOARD · row 13+214's option round

| What | Where |
|---|---|
| **The board** | https://claude.ai/code/artifact/1953cc83-99b9-448c-be72-067e08312842 |

Four buzzer forms on the real toss-up screen, one page load, stacked per
the 08-31 law, each armed / buzzed / flipped. Shooter:
`buzzer-board.mjs` in the session scratchpad (one-off, mode B).

### THE TUNNEL ROUND · his sitting, boarded for picks

| What | Where |
|---|---|
| **The round** | https://claude.ai/code/artifact/70da2273-f14b-4b58-b81d-fa509ced78ae |
| **His art** | https://drive.google.com/drive/u/0/folders/14PwnDHiU-gidzOw1lpKa1nyTpgiYZL1A (Drive, 20 leaf folders) |

86 takes across 20 slots, numbered for good, flagged, one pick per slot.
Inventory and thumbnails in the session scratchpad (tunnels/); the raw
files stay on Drive until picked, then land in docs/play/assets/courts/.

### THE ENTRANCE TUNNELS · the intro cinematic's prompts, with copy buttons

| What | Where |
|---|---|
| **The tunnel prompts** | https://claude.ai/code/artifact/1b2693ce-1694-4f22-89a8-62c49f5447b6 |
| **Tunnel Round Two** (WAS / NOW / ALT per slot, the push trade-off) | https://claude.ai/code/artifact/4d0cc226-cbae-4a7b-bb7b-8aaadd1cb535 |
| **The Entrance, Hardwood** (real in-game frames, phone and wide, branch link) | https://claude.ai/code/artifact/704c3a53-acd7-47a2-b7cc-25d8d073a773 |
| **The Referee Piece** (four colour rules on the real figurine, at centre court) | https://claude.ai/code/artifact/4622873e-1a06-4104-90e9-bdf572d3854e |
| **The Drop** (four camera moves on the real court, moving, the landing, the pull-back) | https://claude.ai/code/artifact/19606ba5-fff9-456c-86e2-954bbd2b6ac1 |
| **The Opening, Beat by Beat** (what is on screen at each beat, one open choice) | https://claude.ai/code/artifact/0f818422-f1ae-423d-97d9-9dd18d143adc |
| **The Opening Rebuilt** (before/after: loading, walk onto the real court, the drop, the race, the return) | https://claude.ai/code/artifact/c007cf16-bd2e-48e4-a713-35bad06ff159 |

Source is `design/COURT-SKINS.md` § THE ENTRANCE TUNNELS (added 08-31);
one Firefly paste per court family in both aspects, every box measured
under 1024, Classic deliberately code-drawn. Row 215.

Source is `design/PLACES-ART-BRIEF.md`; the page is generated from it by
`python3 tools/artbrief-artifact.py <out.html>`, so edit the markdown and
republish, never the other way round.

### THE POSSESSION BOARD · row 239's concept board, 09-05
<https://claude.ai/code/artifact/27ef4220-ee68-4d38-8779-d3abedade3c8>
Five ways a possession could run, drawn beat by beat at phone size on the
game's court shapes: A one thing then their step (recommended), B move one
then pass, C three moves then shoot (retired), D build answer finish, E lock
and play; the play-pick screen he described; the side-by-side; the six
rulings on his desk; the research gaps; where 09-05 crosses a lock. Source:
design/possession-flow-2026-09-05/ (memo, scout, eight concepts, eight
critiques, three game-family passes, the mock kit). Mocks, not screenshots.
Section H (09-06): his answer and the four-review feedback on his turn cap.

### TIP-OFF TO TURNOVER · the plain-language walkthrough, 09-07
<https://claude.ai/code/artifact/2c8b3b1a-dfa8-4d19-ae8b-15b28a0afc19>
His ask 09-07 (*"plain language... walk me through from tip off/jump ball
to a full possession both ways with this new play style and all of your
recommendations present... a VERY clear list of your asks... in its own
container"*). The eleven-sentence rulebook as recommended, the jump ball
and the two pick screens, possession one (you, nine moments) and
possession two (them, eight moments) drawn on the same kit, every
suggestion tagged green and every ruling of his tagged blue, a rule-to-
screen table, and the twelve decisions with a one-word answer line each.
Source: design/possession-flow-2026-09-05/board/walkthrough.html (inline
flowkit.js and pickscreen.js to republish).
Sections 7 and 8 (09-07): his answers, every rule ruled, the big man drawn
both ways (he picked the count).

### WHO AM I, HOW IT MOVED · the mock-up's two option rounds, 09-10
<https://claude.ai/code/artifact/be4ecd16-7484-4bed-96d9-9893ac375835>
Row 252, his *"Build all, let me see comparisons."* Round A, who am I on
the board on my turn (five options, each on your turn and the machine's);
round B, how the machine's move shows (four options). Shot by the game on
the real court at phone size; a copy-out at the bottom for his picks.
RULED 09-14: A5 and B1, built as the mock-up's defaults.
Harness tools/flow-options-board.mjs; frames
design/shots/possession-options-2026-09-10/.

### THE FOURTEEN-DAY CUT · row 255's scope board, 11-05
<https://claude.ai/artifact/8mW3m1qw5CKx2hjSaTdpNZ>
November 1 was ruled 10-18 and passed with no ruling, no cut and no
launch. The page is the arithmetic of fourteen days of work from whatever
day he restarts: the project's measured pace (rows closed per ship day,
quiet days, ruling-to-built lag), every open row on list 1 sized against a
comparable shipped thing, three candidate scopes with two verdicts each,
the bank rule options with projections, the mechanics of the day, and my
pick after the options. Three rulings on it: the scope, the bank rule, the
date; a copy-out line at the bottom. Built by `python3 tools/scope-board.py`
from design/scope-cut-2026-11-05/result.json (the workflow's return value,
committed the moment it landed); camera tools/scope-board-check.mjs. Read
against the repo by five skeptic lenses on 12-11 and 12-12
(tools/scope-board-skeptics.js, one run per lens; the survivors sit in the
same directory and tools/scope-fixes.py applied them); republished 12-12.

### THE POSSESSION MOCK-UP · the new rules on the real court, 09-07
<https://raw.githack.com/aselkridge/ball-knowledge/claude/locked-brief-build-078n10/docs/play/?flow=new>
Against the machine, you are the orange side. `?flow=local` is one phone,
both sides by hand. The shipped game with the flag off is unchanged. The
engine is docs/play/flow.js; the rules are DESIGN § 8a as ruled 09-07.
Gates: tools/flow-check.mjs, tools/flow-cpu-check.mjs.

### THE PAPER TEST KIT · three printable sheets, 09-07
<https://claude.ai/code/artifact/791fe98c-bef1-4119-80f4-b4ce1afb1be1>
Print landscape, letter. Sheet 1 the court (15 by 8, lettered squares,
the keys, cut-out chips with each position's move range). Sheet 2 the
rules exactly as ruled on 09-07, with a die-and-ten-count stand-in for
questions. Sheet 3 the tally: ten possessions, seconds and turn changes,
the three questions only the afternoon can answer. A photo of sheet 3 is
the report. Source: design/possession-flow-2026-09-05/paper-test.html.

### THE PLACES spike · one url, versioned in place

| What | Where |
|---|---|
| **The spike** (v3 live) | https://claude.ai/code/artifact/b85a3fd1-b835-4a64-9073-7db9759d4006 |

Never mint a new url for it. `python3 tools/spike-build.py` regenerates
`docs/dev/places-spike.html` (fonts and facing A carried forward, facing B
generated from `blacktop-b-bgwide.jpg`), `node tools/spike-check.mjs` proves it
at 390 and 1440, then republish to the url above. The `<title>` is the artifact's
name and beats the publish parameter, so the builder rewrites it.
| Its source of truth | `V0.md` → THE ORDER, TWO TRACKS. **The page is a VIEW.** Change V0, then rebuild — never edit the page to say something V0 does not. |
| Build script | `python3 tools/order-card.py <out.html>` — inlines the game's own four faces, fails on any unreplaced placeholder or row-count mismatch |
| The look | The game's palette copied verbatim from `docs/play/index.html` `:root`; Track A is HOME orange, Track B is the AWAY blue, because the game already has two teams |

### COMPARISONS — one page per visual change, before beside after

The standing rule is in `CLAUDE.md`: anything that changes how the game LOOKS or
READS ships a side-by-side before it merges. Each page is its own artifact and
its own build script, and they all share one set of page furniture — Anton
display, Space Mono utility, arena orange, before in muted grey and after ringed
in accent — so the whole series reads as one document.

| When | What changed | Where |
|---|---|---|
| 2026-08-08 | Menu re-ranked (Online to 02) · the coach stops the Daily Five clock · the `?daily=reset` testing door | https://claude.ai/code/artifact/2670a986-0718-429b-9a5f-424a3e2cb991 |
| 2026-08-08 | **THE MAIN MENU REDESIGN, build one.** Classic beside new, phone and desktop, both themes, plus the four bugs the comparison caught. Build: `node tools/menu2-shots.mjs` then `python3 tools/menu2-artifact.py shots/menu2.html` | https://claude.ai/code/artifact/b23c7e3d-357a-4878-9b2c-9aa8f6a9996d |
| 2026-08-09 | **THE PLACES, SPIKE V2.** Does a push-in feel like walking? Head bob, footsteps and a near layer as switches you can throw, a straight A/B against the v1 camera-only move, and turning demonstrated out of the same photograph. Build: `python3 tools/spike-build.py`, check with `node tools/spike-check.mjs` (42), measure the parallax with `node tools/spike-parallax.mjs <dir>` + `tools/pxdiff.py`. **The page IS the artifact**, published straight from `docs/dev/places-spike.html` | https://claude.ai/code/artifact/b85a3fd1-b835-4a64-9073-7db9759d4006 |
| 2026-08-09 | **PICK THE ONE-SHOTS (sfx audition).** 51 sliced candidates from the sound folder: play, Keep/Kill, copy verdicts. Rebuild: `node tools/sfx-slice.mjs` then `python3 tools/sfx-audition-build.py <out.html>` | https://claude.ai/code/artifact/6897b7dd-35c2-413e-99ac-8edb5d034f77 |
| 2026-08-09 | **THE DAILY FIVE, STAGED (B5c sample).** Playable: the arc + splash, the brick + carom, defense announcing itself, the three endings, and a today-mode toggle for contrast. Build: `python3 tools/theatre-sample-build.py`, check: `node tools/theatre-sample-check.mjs` | https://claude.ai/code/artifact/efc4fa3d-e5ac-4184-9bf8-34f9f1aa3809 |
| 2026-08-16 | **THE DAILY FIVE THEATRE, ported into the real mode.** The flight, the rings, the carom, the slam, Defend-the-Floor round two on the dusk court | https://claude.ai/code/artifact/035d493d-53fa-401b-bd6d-b9d33a4f5f16 |
| 2026-08-16 | **THE RIM SEAT.** Re-measured ring centres and the ball-radius seat, after his *"a bit off... also a bit low"* | https://claude.ai/code/artifact/eb5e88e9-9bdf-4b0f-b83e-63d75db4f2ed |
| 2026-08-16 | **THE FIVE RESPACED.** Round-one spot chips re-anchored to the painted court's own geography, with the deep-to-shallow collision clamp | https://claude.ai/code/artifact/98b35c77-89ca-452f-ab9b-90b369df4862 |
| 2026-08-16 | **THE VS STINGER AUDITION.** Four alternative takes on the lightning hit, after *"it's horrible"* | https://claude.ai/code/artifact/a9bee34b-239e-44fa-89f7-3d2b2e73cd43 |
| 2026-08-16 | **THE BANNER BOOK.** Every top-strip sentence in the game with keep / trim / cut verdicts, awaiting his red pen | https://claude.ai/code/artifact/5faef9fd-46e8-4943-9562-6bc7eeeca364 |
| 2026-08-16 | **WHEEL vs MENU.** The two shapes for the player's turn options side by side; he picked the menu | https://claude.ai/code/artifact/fb6283ae-ee6b-47ee-97aa-efe961db2aba |
| 2026-08-16 | **THE SETUP CAROUSEL.** The peeking picker he specified, replacing the stack of grey buttons | https://claude.ai/code/artifact/2527b1f2-70e6-4c22-a5c7-04ea1e39c1cb |
| 2026-08-16 | **THE PLACES ART BRIEF.** The career round: three room stages, the career gyms, the cutscenes, the shop | https://claude.ai/code/artifact/1a35a96f-5a7a-46b4-8966-e8197e64e746 |
| 2026-08-16 | **THE LANGUAGE REVIEW.** Twelve places the game explained itself to its author instead of to a player, every before and after | https://claude.ai/code/artifact/0937c0c6-3fef-4029-8534-ab954d993afd |
| 2026-08-17 | **THE CAP ON A SWEEP.** Crown versus stamp for the grad cap, twelve real frames; he ruled BOTH IN SEQUENCE | https://claude.ai/code/artifact/07a9e25c-5df5-4da4-94b3-e5001104c6fe |
| 2026-08-18 | **WHOSE TURN IS IT.** Mockup of the turn-clarity build: the handoff slam, the action dock, the They're-up strip with a CPU bark, the duplicate-name block | https://claude.ai/code/artifact/1b00be8a-321f-43ad-b0e3-3780fa1e8e0e |
| 2026-08-18 | **THE ONE DEFENSE.** Priced duel tiles, closed two-man lanes, the retired spacing picker; same scenarios shot on old and new code | https://claude.ai/code/artifact/34edbc30-3a9a-4524-b5ea-095825672b3a |
| 2026-08-18 | **IS THE FLOOR TOO SMALL?** The defense-rules floor analysis: nine measured maps, the bigger-board comparison, the verdict | https://claude.ai/code/artifact/6a336da6-557f-40de-abfa-5eb6f90c578d |
| 2026-08-17 | **NAMED IT OR ICED IT.** Both Heat Check endings, four beats each, plus the two defects the shoot turned up | https://claude.ai/code/artifact/bba94895-6e33-4676-93ba-9fca2a88bcd8 |
| 2026-08-19 | **THE COURT OPTIONS.** All six floor families running, after his *"why was the floor just colored panels if I had went and sourced the floors all that time ago?"*; he ruled hardwood the default off this page. Build: `node tools/board2-shots.mjs` then `python3 tools/board2-artifact.py` | https://claude.ai/code/artifact/ac2deae2-5aaa-4b40-9a09-0d752036a1ee |
| 2026-08-19 | **IS THE BOARD TOO SMALL ON A PHONE?** The court measured through the game's own projection at four screen sizes, and the camera angles that would fix it. Measured on real renders with `node tools/camera-sweep.mjs`, never modelled | https://claude.ai/code/artifact/db9d9d9c-66f5-4cf6-93ff-e171eae67405 |
| 2026-08-19 | **THE BOARD REBUILD.** The whole 08-19 run in one page: the floor, the inlaid grid, the jersey numbers, the figurine lighting and silhouette, the clean board. Build: `node tools/board2-shots.mjs` then `python3 tools/board3-artifact.py` | https://claude.ai/code/artifact/acf351bf-f6dc-48cb-88ec-6c62c453944e |
| 2026-08-20 | **THE HEAD.** One defect, five attempts, and why four were the same mistake, after his *"the whole head should be a single shape, not two put together"*. The before is reconstructed live by the `head-capped` variant rather than stored, and the profile diagrams are drawn from the shipped numbers. Build: `node tools/board2-shots.mjs head-capped ship` then `python3 tools/head-artifact.py`, check with `node tools/page-shots.mjs design/head-compare.html design/shots/head` | https://claude.ai/code/artifact/a9f0fe5f-dc7b-49cd-a39c-27208ae9c284 |
| 2026-08-20 | **THE COURT TURNS UP THE SCREEN** (row 22). The phone board goes 20.2% to 51.4% of the screen on a responsive camera, with desktop proved untouched at 0 pixels, the ten cameras swept, and the near-basket question open for his call. Build: `node tools/board2-shots.mjs ship cam-before` then `python3 tools/court22-artifact.py`, check with `node tools/page-shots.mjs design/court22-compare.html design/shots/court22` | https://claude.ai/code/artifact/5b48c937-1f16-4d76-80aa-d4e2a30d2f59 |
| 2026-08-20 | **FIVE HOOP FRAMES** (item 2). Four alternative stanchions beside the current one, shot side on and from behind, with nothing chosen. The first option board built BEFORE a decision rather than after one. Build: `node tools/board2-shots.mjs ship frame-goose frame-fan frame-drop frame-park` then `python3 tools/frames-artifact.py` | https://claude.ai/code/artifact/5a11cafd-7ce4-45e4-b5fc-e9a366e41f6d |
| 2026-08-20 | **THE MENU HEADER** (item 3). Five headers side by side with the measured screen cost of each, nothing chosen. Build: `node tools/head-shots.mjs` then `python3 tools/head3-artifact.py` | https://claude.ai/code/artifact/d6bca286-0865-4c8d-9de9-2d4443c344d2 |
| 2026-08-23 | **ONE TAP OF THE COACH** (item 103, the coach). His speed dial, built properly from his reference image, beside one-tap-one-tip. Both anchored above the dock band after the first render put them through the SHOOT strip. Build: `node tools/coach3-shots.mjs` then `python3 tools/coach3-artifact.py` | https://claude.ai/code/artifact/e815d3c9-8100-471f-8322-5a38cf466466 |
| 2026-08-22 | **WHERE THE COACH STANDS** (item 103, the HUD). The coach as a button in the two places he named, bottom left opposite the music or in the pause menu beside the score, using the portrait the game already had rather than a drawn icon. Supersedes the top-right question-mark board. Build: `node tools/coach2-shots.mjs` then `python3 tools/coach2-artifact.py` | https://claude.ai/code/artifact/7264579f-52ca-4acf-b330-6d81d2eee3ca |
| 2026-08-22 | **MUSIC ON THE CLOCK** (item 103, the HUD). The in-game music button as a one-tap stop/play switch, with the boombox returning only on pause. Three glyph options, both states, and the measured problem it fixes: today one tap opens a 202x162 player on top of the floor with the clock running. Build: `node tools/music-shots.mjs` then `python3 tools/music-artifact.py` | https://claude.ai/code/artifact/0dc0e796-982b-480f-bbca-b65bd5f3a12d |
| 2026-08-22 | **THE COACH CORNER** (item 103, the HUD). The coach button under the shot clock in both icons he named and both states, with the music button in every frame so the pair reads together. Records the whistle attempt failing at 19px, and the measured mismatch between the two corners. Build: `node tools/coach-shots.mjs` then `python3 tools/coach-artifact.py` | https://claude.ai/code/artifact/2a585c2e-0ff2-4905-8ee6-9f7076fe29a7 |
| 2026-08-22 | **PAUSE AND REPLAY, UP TOP** (item 103, the HUD). Both pause treatments he asked for with the replay button beside each and both of its states, at 390px. Nothing chosen. The measurement that decides it: the phone dock is 99px, so the symbol leaves 32px spare and the word leaves 10px. Build: `node tools/hud-shots.mjs` then `python3 tools/hud-artifact.py`, check with `node tools/page-shots.mjs design/hud-board.html design/shots/hud/page` | https://claude.ai/code/artifact/0ef25906-9fb6-4352-9d1b-ee09b0c83b9f |
| 2026-08-22 | **SIX MOMENTS OF A TURN** (item 103, step one). A counted census of what is on screen at each moment of a possession, next to what a player needs to KNOW and can DO. Seven utility buttons at every moment against zero to three turn controls. Build: `node tools/moment-inventory.mjs --shot` then `python3 tools/moments-artifact.py`, check with `node tools/page-shots.mjs design/moments.html design/shots/moments/page` | https://claude.ai/code/artifact/4e4d7e68-2dea-440a-b012-9e74650bfeba |
| 2026-08-22 | **ROWS 18 AND 19, RE-JUDGED** (items 4 and 5). Three states rather than two, on his *"I don't think I'm happy with the results yet"*: before the 08-19 text fix, the fix as it landed, and the live build where the row 22 camera turned the grounded dock into a strip with MOVE off screen. The clip marker is drawn on the measured rect, not sketched. Build: shoot `before` from d95e527, `after` from ec552bb and from the working tree with `node tools/turn-shots.mjs`, then `python3 tools/text18-artifact.py`, check with `node tools/page-shots.mjs design/text18-compare.html design/shots/text18/page` | https://claude.ai/code/artifact/fcfd774f-279a-4a0e-ad2b-4ca028c0ce6d |
| 2026-08-25 | **THE DESIGN BIBLE RULINGS** (item 111). The eight decisions that turn the visual census and the 20-screen audit into law: what LIT means, the orange and ink ladders, radius, type and elevation scales, the radio, Sedgwick Ave, and the font shop with live samples and buy links. Build: assembled from `tools/visual-census.py --json` and the audit result; republish after his rulings land | https://claude.ai/code/artifact/1cf27566-ed1c-447b-9910-6bd0c9aece01 |
| 2026-08-26 | **THE DISPLAY VOICE** (F ruling shipped). Before/after for the Anton to Big Shoulders Black swap: seven guarded pairs, phone and desktop, Sedgwick's territory shown kept. Befores from a git worktree at the pre-change commit | https://claude.ai/code/artifact/ed6e0724-3013-4e06-a431-a528a83d3054 |
| 2026-08-26 | **THE LIT SWEEP, PART ONE** (row 189). Before/after for the first two lit-law surfaces: the league picker and the settings audio card, with render guards | https://claude.ai/code/artifact/ad4a42ed-8d56-411a-a31a-de3f9e31232c |
| 2026-08-26 | **THE LIT SWEEP, COMPLETE** (row 189 closed). Era, squad, streak and the music tab before/after, the standing gate, the play-layer hunt verdicts | https://claude.ai/code/artifact/c5932384-83f6-4855-bc8f-c76ead411d6b |
| 2026-08-26 | **THE RESERVED BAND** (row 190 closed). Floating chrome never sits on copy: the band, the chevron's scrim, the boombox that folds; before/after both viewports | https://claude.ai/code/artifact/f688fc0e-7613-4a69-9280-0e0e4c4bf269 |
| 2026-08-27 | **THE SETUP FLOW, STRAIGHTENED** (row 192 first pass). The league collision, the word floor, the era line, the three formats, the level blurb and the radius ladder, with before and afters, plus the two items that are his to rule | https://claude.ai/code/artifact/04f23ee3-439b-400e-9355-3a79345e8bef |
| 2026-08-28 | **The local relay and the two-peer harness.** `cd server && npm install`, then `PORT=8901 node index.js`, and drive it with `node tools/two-peer.mjs` (game server on :8899). Two headless phones join one real room over the real relay; `?server=ws://127.0.0.1:8901` is a parameter the build already reads, so nothing is patched to make it work. Health check: `curl http://127.0.0.1:8901/health`. First two-browser check in the repo, and the instrument row 128 is verified with | local only, no URL |
| 2026-08-28 | **THE ROAD TO THE TWENTY** (the ruled order, row 206 closed). Seven stops in order with one line each on why it sits there, what rides inside each stop and what closes with it, what moved and why, and the two caveats. This REPLACED the analysis board it was published from: that page argued the case in five waves and he said it was too confusing, which was fair, he had asked what to do and not why the list was wrong. Build: `python3 scratchpad/order-page.py`, which reads BUILD live out of TODO.md and FAILS if the page names a row that is not there or claims an order the file does not have. Republish after any re-order | https://claude.ai/code/artifact/52d2dbe2-6310-4ec2-9b26-993422f6d039 |
| 2026-08-29 | **THE COACH HIGHLIGHT BOARD.** Five ways the coach could mark the thing he is pointing at, each on the real screen in two subject shapes (the countdown glyph and a real button), motion frozen at the same instant so the only difference is the option. **RULED: option 1, the ring.** Rebuild: `node scratchpad/shoot-highlight-options.mjs` then `python3 scratchpad/build-hl-board.py` | https://claude.ai/code/artifact/7e0e501d-533d-4000-8ebf-182c09b88550 |
| 2026-08-28 | **THE TUNNEL INTRO, rough pass.** A working preview of the tunnel-to-tip-off cinematic he described: the push toward the light, the sky-to-court drop, center court close-up (two silhouettes, a ref), then the confirmed toss-up beats (countdown explained, both buzzers the instant the card appears, the question typing itself out) into a Game Starts card. Stand-in art only (CSS rings, no photo) — his ruling was source the art, build the movement. Skip works mid-sequence, reduced-motion completes. Build: `python3 scratchpad/tunnel-demo.py`, then verify with `verify-tunnel.mjs` and `verify-skip.mjs` before republishing | https://claude.ai/code/artifact/569949f9-525e-4ac3-8289-5a27167a35fe |
| 2026-08-28 | **THE SETUP ROAD** (his six, answered). The three repairs proved, the six forward controls cropped off the walked flow at one shared scale (five agree to within 1px of height, the league screen's is a 135x36 pill inside a card), the whole CPU road as a filmstrip with what each stop calls itself and how many things wear the accent, the rules page measured at 12 non-grey colours with LEGEND lit while unpicked, and the B19 spec written from his own Apple video set beside his own words. Carries two option LISTS awaiting his pick: the rules-page redesign (row 203) and the flow study (row 12). Build: `python3 scratchpad/pack.py` then `road-page.py` | https://claude.ai/code/artifact/71d015f7-378b-4d97-967a-a10ebba294f6 |
| 2026-08-27 | **THE MENU GOES QUIET**. Option A built (four lit down to two), the back arrow and the volume rail brought under the same ruling, and three ways to close the court card's double frame | https://claude.ai/code/artifact/fb3f6e3f-40f5-4c2b-8ddb-9db3cd3d9862 |
| 2026-08-27 | **THREE SHIPPED, ONE TO PICK**. The re-arm control in both its states, the theme block and the crate hint with before and afters, and the main menu's lighting as three renders on the real screen | https://claude.ai/code/artifact/dec60201-0e3b-4eb7-89f2-212c1682eeee |
| 2026-08-27 | **SIX ANSWERS AND A BUTTON** (his settings walk, answered). Four Start over options at real size with measurements and a recommendation, the lit-element count on settings and the main menu, the retired numbered menu before and after | https://claude.ai/code/artifact/540816e8-b37a-4a9d-8ac7-4e2e23981747 |
| 2026-08-26 | **THE SETTINGS WALK** (row 191's opener). The settings screen measured and pinned, seven items numbered so he can point at a number, the title-clip fix shown before and after at four sizes, and the two gate finds of the day | https://claude.ai/code/artifact/1c8362fd-bcf4-4183-b345-5a86d200b59d |
| 2026-08-26 | **THE OWNER'S MANUAL** (Aaron's private page, never shipped to players). How the game actually works: the detailed version, the very plain version, the lunch-and-learn skeleton. Re-measure and republish when the architecture changes | https://claude.ai/code/artifact/df355cee-3011-4c1b-83a6-7acfb043722b |
| 2026-08-24 | **THE WHOLE LIST.** Every row of TODO.md's six lists on one page, 102 rows, with BUILD in the ruled order to the twenty (his 08-24 ordering ruling). Generated FROM the file so it cannot drift: republish after any meaningful list change. Build: `python3 tools/list-artifact.py <out.html>` then publish to this URL | https://claude.ai/code/artifact/dab6fedc-5f69-4e17-9ca8-53853fa9e3a0 |
| 2026-08-24 | **THE TWO-CONTROL HUD** (item 103 shipped, plus fixes 108 and 109). Before/after of the shipped dock (pause symbol A, replay with grey/orange states, roomy inset, 64px desktop, the ⋯ tray retired), the rulebook-Back landing on the timeout again, and the mid-match rulebook withholding its drill launchers. Real screenshots both viewports; the befores shot from a git worktree at the pre-ship HEAD. Gates: `tools/hud-check.mjs` 24, `tools/pause-paths-check.mjs` 35, all sabotage-proved. One open question on the page: does the grey replay still read as a control at 30px? | https://claude.ai/code/artifact/a4ededa4-abfb-40ab-97fd-5d22c2a80bf3 |
| 2026-08-09 | **THE COACH AND THE DRILLS.** The Gym's half court before and after (invented lines beside real measurements), then both exhaustive lists: 66 drill candidates, 256 coach moments in 19 entry points, and the count that killed the priority scheme. Build: `git show 366ca2c:docs/dev/gym-sample.png > /tmp/before.png` then `python3 tools/coach-artifact.py /tmp/coach-lists.html /tmp/before.png`. Generated FROM `design/COACH-AND-DRILLS.md`, so republish after any edit to that file | https://claude.ai/code/artifact/26fb5cf8-5f2c-4d89-b860-65c8ba8ff7dd |

Build: `node tools/menu-order-compare.mjs` (needs `docs/` served on :8899) for the
shots, then `python3 tools/order-artifact.py shots/order.html`. The comparison
script mints the BEFORE tree out of git and deletes it again — never from a
working copy, and never from a `.bak`, which was used once here and already
contained two of the changes it was supposed to be the control for.


## ⏰ Scheduled Routines (claude.ai — manage in the Routines UI)

Three yearly **volatile refresh** runs (backlog V6, event-anchored). Each fires a
fresh Claude session that verifies the volatile card index + stale player
records, applies fixes on its own branch through `tools/audit.py`, pushes, and
sends a phone notification. **Never auto-merges — Aaron merges.**

| When | What it follows | Trigger id |
|---|---|---|
| Oct 25 · 14:00 UTC | WNBA Finals + awards | `trig_01PoKW2jfu8nmYZkg3A78MNs` |
| Feb 12 · 14:00 UTC | NBA trade deadline | `trig_01QHe6pTbf1iB4C4pGgwif5z` |
| Jul 15 · 14:00 UTC | NBA Finals + draft + free agency | `trig_019wBHiLQkh9n2v6ubamNUPA` |

First-ever firing: **Oct 25, 2026**. Sanity-check that first run's branch before
merging — it's the shakedown cruise.
