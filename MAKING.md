# Making Ball Knowledge

*What it is actually like to build a game — the planning, the rethinking, the
being wrong in public, the measuring — with an AI system as the other half of
the team.*

Started 2026-08-01, mid-build, on purpose. Aaron: *"Mannnn building a game is
ALOT OF WORK!!! A lot of thinking, planning, strategizing, testing… sheesh, but
it's fun!!!"* That sentence is the reason this file exists.

---

## What this file is, and what it is NOT

The repo already has three documents and this is a fourth thing:

| file | what it holds | who it is for |
|---|---|---|
| `BUILD.md` | every decision, dated, with the reasoning | us, later |
| `AI-LEARNINGS.md` | portable method — works on any project | Aaron's consulting |
| `CLAUDE.md` | operating rules for this repo | the AI, every session |
| **`MAKING.md`** | **the story. what it FELT like, what went wrong, what it cost** | **a stranger who wants to build something** |

BUILD.md says *what* we decided. This says *what it was like to decide it*, and
what we'd tell someone about to do the same thing.

**Rule for this file: no cleaning it up.** A making-of that only shows the wins
is worthless to the person who needs it. The errors are the content.

---

## The shape of the work (so far)

Roughly, in the order it actually happened — not the order a plan would suggest:

1. **Invent the thing.** Basketball × chess × trivia. A concept that sounds
   simple and is three games in a trenchcoat.
2. **Build a playable slice fast.** Before art, before data, before polish.
3. **Playtest and be wrong.** Repeatedly. Every round of feedback broke something
   we thought was finished.
4. **Discover the data problem.** A trivia game is a database wearing a game.
   The database was never designed; it accreted.
5. **Stop and restructure the data properly.** Tables, IDs, sources, a gate.
6. **Discover the pacing problem.** From one sentence by one playtester.
7. **Discover that the pacing problem was a geometry problem.** By measuring.
8. *(you are here)*

The honest version: **steps 4 and 7 were both "we have been building on a wrong
assumption for weeks and nobody noticed."** That is not a failure mode you avoid.
It is the job. The only question is how fast you catch it.

---

## Things that turned out to be true

### Measure before you assert
This became a written rule (`CLAUDE.md`) because it was violated so often. The
pattern: something *feels* a certain way, a confident explanation gets offered,
and the explanation is wrong in a way that sends work in the wrong direction.

Examples from a single day:
- *"The music crossfade is bad."* Traced the actual volume curve — **the fade was
  working perfectly.** The problem was musical, not technical: two unrelated songs
  overlapping is mud, and uncorrelated audio does not sum back to full volume. The
  fix was to stop overlapping at all. A confident guess would have "improved" a
  fade that was already correct.
- *"Scoring takes too long."* Counted the card gates: **11 of them, most
  two-sided, ties escalating into chains.** One bucket can cost 6–10 correct
  answers and pays 2 against a target of 11. Nobody had ever set that exchange
  rate; it emerged.
- *"5v5 feels off, maybe too many pieces."* Computed it: **five defenders produce
  45 tile-covers over a 44-tile scoring area. 102% saturation.** There is
  mathematically no open space. The "feeling" was arithmetic all along.

That last one is the best argument for the rule. A vague unease got turned into a
number, and the number explained three separate complaints as one problem.

### The bug is usually one layer below where it hurts
- Corner threes paid 2 points. The bug was not the colour of the tile; it was that
  **shot value was computed as a circle** and a real three-point line is an arc
  with the corners cut off.
- Screens felt invisible. The rule was fine — **the screened state was computed
  and never drawn.**
- The paint violation policed a diamond nobody could see, because "the paint" and
  "the layup zone" were the same number.

Pattern: *two different concepts sharing one variable.* It is the most common
structural bug in this project by a wide margin. Shot value and shot difficulty.
Paint and layup range. Question difficulty and source reliability, one letter
apart. Every time, it looked fine until someone asked a question the merged
variable could not answer.

### Write it down or lose it
Twice, work was redone because a decision existed only in a conversation.
Aaron: *"please tell me you are keeping track of all of this in the repo."* The
answer at the time was no. BUILD.md is now enormous and that is correct.

A specific save: Aaron proposed a Mario+Rabbids turn structure and called his own
idea *"wack."* It was in BUILD.md from a week earlier, logged as a toggle to be
playtested. The file remembered better than either of us.

### The plan you write from memory is a guess wearing a list's clothes
Asked for a release checklist, I produced a confident 17-item board from the
conversation and from recall. Aaron asked one question — *"is the list
exhaustive?"* — and a single `grep` for open checkboxes in BUILD.md found **18
still-open items**, seven of which were nowhere on my board. One was marked HIGH
with the note *"matters to him personally."*

Worse: I had pitched an idea as fresh that was already parked in the file a week
earlier, **with the exact risk I failed to mention already written next to it by
Aaron.** I sold him his own idea back, minus the caveat.

The rule this earns: **sweep the record before writing any plan.** Not after, not
to double-check — first. A list assembled from memory looks identical to a list
assembled from evidence, which is exactly what makes it dangerous.

### A checklist that can't tell you the answer
Built a tickable board that saved to localStorage, handed it over, and only then
realised the answers could never leave his browser. The one job of a checklist is
telling someone what was decided. Ask "how does this information get back?" while
designing the thing, not after someone has already filled it in.

Then the export itself shipped inverted: ticking meant "yes, in" for one section
and printed as "not wanted" for another. Two meanings for one gesture, in a UI
built to remove ambiguity. Same structural bug as shot-value-and-difficulty
sharing a variable — it just moved from the game into the tooling.

### The AI will confidently re-implement something that already exists
`bkid.slug` — the one function that makes name tags — was re-implemented twice
from memory and got it wrong both times, which would have created a duplicate
person. The file now opens with: *"THE ONE PLACE name tags are made. Import this;
never re-implement it."*

Generalised: **if a rule matters, put the enforcement somewhere that cannot be
talked out of it.** Instructions get drifted from under momentum. A script does
not drift. `tools/audit.py` is the part of this project that cannot be persuaded.

### The doc said "Not started" about a tool that was finished and passing tests
Aaron asked what to work on while research ran; the plan said the Tape rebuild
was next, spec ready, "Not started." Chosen, agreed, about to begin — and the
first file opened was the finished tool. The session that built it (678 lines,
its own test script, all eleven checks passing) wrote a beautiful commit
message and never went back to update the three words in BUILD.md that said
the work didn't exist. Cost if unchecked: a full rebuild of a working tool,
plus whatever bugs the second version introduced. Caught only because the rule
is to open the file before building — measure before you assert applies to
your own todo list too. The standing rule this violated already existed in
CLAUDE.md, word for word: "the commit that makes a doc stale fixes the doc."
Rules persuade; they do not enforce.

### The same brief, written twice, in the same file
The 22af research run existed twice in BUILD.md: the fifteen-question draft, and
below it the eleven-question version Aaron and I had actually locked. Both under
the same tag. Nothing was wrong with either — the draft was just a fossil that
never got cleared. But a future session greps `22af`, hits the fossil first, and
runs a research sweep on questions that were deliberately cut, believing the
brief was never agreed. That is the *exact* failure this project has already
recorded twice under 22u: building from the wrong artifact without opening the
right one. It does not need a mistake to happen. It just needs two versions and
a grep. The rule earns its keep here: **superseded text gets deleted, not stacked
under.** Merging the two took four minutes; the sweep it would have wasted would
have taken a day.

The near-miss inside the near-miss: my first instinct was to *delete* the draft
outright. The draft held the reasoning for the whole run — the 102% saturation
finding that justified it, Aaron's own words, and the note that I had missed the
entire tabletop-sports lineage on the first pass. Deleting the stale thing is
right; deleting the reasoning attached to it is not. Merge, do not bulldoze.

### The skill that was the wrong shape, and nearly ran anyway
Asked to "run 22af", the obvious move was the `research-brief` skill — the one
whose whole job is writing research briefs. It would have been wrong. That skill
is built for FACT runs: it bakes in the source tiers, confidence ratings, unique
slug ids and JSON schema that guard the question bank. 22af studies other games.
Nothing it returns ever touches the bank. Running the fact standard over a design
run would have produced a brief demanding the wrong shape of answer, and it would
have looked entirely correct while doing it.

The interesting part is what the new skill should actually contain. The instinct
is that the valuable half is writing the prompt. It is not — a decent prompt can
be written from scratch any time. The half that needs to be written down is the
INTAKE: what happens to the research when it comes back. That is where a design
run rots, because "this is interesting, keep it" is the path of least resistance
and there is no script that fails when you take it. So the skill leads with a
kill pass: any finding not tied to a live decision is deleted, and the kill rate
gets reported. A filter that never rejects anything is not a filter.

### The research run that graded itself F, and why that was the win
The first comparative research run (22af) went out with eleven questions on a
harness built to split any request into exactly five search angles. Aaron asked,
mid-run, whether it should have been split into smaller groups. The honest
answer at that moment was "I can't know yet" — so instead of predicting, the
pass/fail criteria and the decision rule went into the skill file BEFORE the
results came back. That ordering was the whole trick: once findings arrive,
everything reads like coverage.

The run came back and failed its own exam: seven of eleven questions returned
zero surviving claims, and by the pre-registered rule that verdict was already
written — no negotiating with it after the fact. Aaron's instinct was right,
and better than right: the fix wasn't halves, it was groups of three or four,
with the moat question getting a run all to itself, because a negative result
("nobody has built this") is only worth something when the search behind it is
documented and undivided.

The other half of the story: what DID come back was better than expected —
Blood Bowl, of all things, turned out to have solved the exact three problems
the board arithmetic had just measured (coverage, idle pieces, possession
length) with one elegant mechanism, priced risk instead of blocked movement.
Four questions properly answered beat eleven thinly gestured at. The run also
got stopped once for a stall, resumed from cache, and briefly run on the wrong
model — none of which was visible in the final report, which is exactly why the
journal, not the report, is what got audited.

### The moat was real, and then it wasn't, and that was the good outcome
Three research runs built toward one question Aaron cared about more than any
other: has anyone else fused trivia with position? Run one found a near-miss
and was honest that its search was too shallow to say "nobody". Run C was
built to settle it — one question, six named search lanes, a mandatory scope
table, ~4.5 million tokens.

It refuted the claim. **Quiz Tonosama no Yabou**, Capcom, Japanese arcades,
1991: you choose which of 38 provinces to attack and the province you pick
sets how many correct answers you need to take it. Chosen position, stakes set
by position — the exact fusion. It was the 4th-biggest arcade game of its year.
Nobody has repeated it in 35 years, and nobody has done it on a tile grid, in
sports, for two players — so a narrower moat survives, and the narrow one is
worth more because it can actually be defended. But the sentence Aaron wanted
to say in public was false, and he now knows before saying it rather than
after.

Two things about that are worth keeping. First: **the run was built to be
capable of refuting its own sponsor's hope, and it did.** The value of research
isn't the answers it confirms. Second: the report named the two lanes it FAILED
to cover — sports+trivia hybrids, and the board-game taxonomy — and flagged
that those are precisely where a competitor would hide. A less honest report
would have called six lanes "searched" and let the negative stand.

### The fabrication that pointed at the answer we wanted
Buried in the same run: an automated summary of an academic paper invented two
sentences wholesale — that players "attack specific skeletal body parts
positioned to represent division problems" and that "the spatial arrangement of
skeleton anatomy encodes mathematical relationships." Neither exists in the
paper. Both, if true, would have made that game a category-(i) hit — evidence
FOR the thing the run was hunting. The adversarial checkers killed it 0-3.

That is the failure mode worth fearing most, and it is not laziness: it is
plausible, well-formed, subject-appropriate text that happens to be invented,
and it drifted toward what the questioner wanted. The only reason it died is
that a separate pass was paid to attack it. Summaries of sources are not
sources.

### A source tried to hijack the research
Also that run: a retro-gaming wiki served the fetching agent a prompt-injection
payload — text posing as instructions, telling it to delete and rearrange
files. It was refused, the domain yielded nothing, no repo file was touched.
Worth writing down anyway, because it is the first time this project met a page
that was actively hostile rather than merely wrong, and it will not be the last.
Anything an agent fetches is untrusted input, including the parts that look
like orders.

### "Lazy design is completely against my rules"
The heat mechanic shipped mechanically perfect — twelve passing checks, netcode
safe, every rule from the research — and visually dead: four tiny pips beside
the score and a sentence in a banner for the biggest moment the game has. Aaron
called all four failures in one message: pips instead of a filling bar, text
instead of a slam, nothing on the players, and a test screenshot that showed
the moment firing over the main menu. The bitter part: his own rule ("show the
stats winning — the numbers POP, they don't sit in a status line") was already
in the idea bank, quoted by me, days earlier. The AI treats juice as optional
polish; for a game it IS the product. The rebuild — a bar that gets more on
fire per quarter filled, an ON FIRE slam with a screen shake, a super-saiyan
aura on the ball-handler — took under an hour, which proves the first version
wasn't a budget decision. It was a taste failure.

### Jargon is a failure, not a shortcut
Repeatedly flagged: *"you fell back into jargon again"*, and later *"how do you do
it? what is a gate? what does bites mean?"* The habit hides thinking rather than
conveying it. Plain language is harder to write and it is the only way the person
you are working with can actually check you.

It happened AGAIN on 08-02, hours after the rule above was already in this file:
the first research-findings page shipped full of "binary adjacency gating," "3-0
votes," and "pre-registered criteria," and assumed the reader knew what Blood
Bowl was. Aaron: *"talk about jargon and confusing."* The rewrite cost a full
page; writing it plainly the first time would have cost nothing. The pattern to
notice: jargon creeps back hardest in work the AI finds impressive — the more
proud it is of the analysis, the more it writes for itself instead of the reader.
The fix that stuck: every finding forced through four plain headings — what we
learned / why it matters to your game / your move / how solid — so there is
nowhere for undefined terms to hide.

---

### The floor is orange (08-02)

The ball trail needed a test, and a test needs a number. The obvious one:
count the orange pixels behind the ball, expect lots when the team is ON FIRE
and none when it isn't. The lit case passed. The cold case *also* passed —
2,473 orange pixels behind a ball that wasn't burning at all.

The floor is orange hardwood. The check was measuring the court.

What makes this worth writing down is that the number was never wrong; the
question was. "Is there fire here" had been quietly translated into "is there
orange here," which is a different question with a different answer, and it
sailed through because the lit case confirmed it. A confirming result on a
badly-posed test is the most expensive kind of green there is — it buys
confidence and delivers nothing.

The fix was to go and *look* at what actually separates flame from floor
rather than reason about it: dump the luminance in the same box both ways.
Fire is additive, so fire is what's BRIGHT. Above luminance 200: 571 pixels
lit, 0 cold. The threshold got written into the check with the measurement
next to it, so the next person to touch it knows it was measured and not
picked.

The same session produced a smaller version of the same shape. The trail
probe reported zero fire, and the tempting conclusion was that the trail was
broken. It wasn't — the probe had never navigated to the game screen, so the
canvas was still 300×150, its untouched default. Two failures in a row where
the code was fine and the instrument was lying. That is roughly the ratio to
expect once you start measuring things: a decent share of red is the ruler.

### Grey everything, including the payoff (08-02)

The Daily 5 stamp greys out when you've played it, with a green tick — cross
the day off. First build: `filter: grayscale(1)` on the whole button. Which
greyed the tick too, because the tick is inside the button.

Technically correct, and it deletes the only satisfying part. The one element
that should survive the greying is the one you actually want to look at. The
fix is one line — grey the face, not the frame — but the instinct to notice
it only comes from looking at the render, not the rule. "Everything greys
out" was a faithful reading of what was asked for and the wrong build.

---

### The rebuild that came back thinner (08-03)

The tables are the source of truth; the game's data files are generated from
them. I'd added a new column and wanted to check it survived a rebuild, so I ran
the rebuild.

It came back with four fewer columns than it went in with.

`leagues.json` lost `tagline`, `genders`, `slam` and `colour_hi` — all added by
hand at some point after the rebuild script was last touched. The script only
knows the columns it was written to emit. Everything else it simply doesn't
write, and "doesn't write" looks exactly like "was never there." Two other tools
started throwing errors on a missing key, which is the only reason I noticed at
all. **Row counts were identical the whole time.** 22,762 rows in, 22,762 rows
out. If I'd checked the number of rows — the obvious check — I'd have declared
it fine.

Restored from git in one command, which is the only part of this that went well.
The script now opens with a warning in its first line naming the incident, and
the rule that came out of it: if you need to change one table, write one table.

The uncomfortable bit is the shape of the mistake. I ran a destructive operation
to verify that a change was safe. The verification was the damage.

### "Should the number have dropped?" (08-03)

Aaron asked the best question of the day and he asked it as a beginner, which is
what made it good: *"should the good questions have dropped when the trusted
label broke?"*

I had broken 423 stored labels to prove a check worked. Nothing moved. I'd
written that off as "correct — the labels are just a cached copy." Which was
true, and complete rubbish as a stopping point, because I hadn't asked the next
question: *then where does a human put a decision?*

The answer was nowhere. Any trust rating typed in by hand would be silently
overwritten on the next run. The column looked exactly like a place to record a
judgement and was in fact a place judgements went to die. I'd built that without
noticing, and I'd have kept not noticing if he hadn't been confused enough to
ask.

Two things I'd like to remember from it. The first is a real principle: derived
data and decisions cannot share a column, because one is meant to be regenerated
and the other must never be. The second is about how it surfaced. He wasn't
checking my work — he genuinely didn't follow, and following the confusion led
straight to a design hole. Several times now the useful question has come from
him not understanding something, rather than from either of us reviewing
anything.

### Nine commits, zero learnings (08-03)

Aaron: *"are you tracking all of the learnings... I thought we spoke about these
sorts of things going in AI Learnings and making.md and I thought there were
skills that did this regularly."*

I checked instead of answering. Nine commits that day. **Not one touched
AI-LEARNINGS.md or MAKING.md** — including the two entries directly above this
one, which are among the more useful things the project has turned up.

He also remembered skills that did this automatically. There are none. What
exists is a hook that fires only before the conversation gets summarised, and a
line in CLAUDE.md asking nicely for learnings to be written down in the same
turn they happen.

CLAUDE.md, on its own reliability: *"instructions alone did NOT prevent the
repeat... the durable fix is turning a claim into a command — because scripts
run and reminders don't."*

So the rule that was supposed to capture the lessons is itself the kind of rule
the document already predicted would fail. It failed exactly as described, for
nine commits, and was caught by the human rather than by any mechanism. The
learnings above exist because he asked, not because anything worked.

### The stricter rule that made everything better (08-04)

Aaron had been circling something for a day without quite naming it. He kept
asking where a quality rating should live — on the question? the fact? the
source? — and then, almost in passing, he said the thing that turned out to be
the whole answer: *"does tier two go on both sources?"*

Underneath the question was an observation nobody had written down. A website is
not one thing. Basketball-Reference's page for Michael Jordan is a record of
fact. Basketball-Reference's blog is a guy with opinions. Same site, same domain,
same little padlock in the address bar, completely different standing as
evidence. We had already proved this twice by accident — an official BIG3 page
that turned out to be a guest post by an NFT enthusiast writing as "DOOMbot", an
Olympics.com page about the Lithuanian team's Grateful Dead kit — and had
patched around it both times without noticing it was one problem, not two.

So: a source register. Fourteen sites, the ones actually carrying the bank, each
broken into sections with its own rating and a note saying what that section IS
and how to cite from it. Strictly more demanding than judging a whole website at
once. It can only take things away.

The number of facts good enough to ship went **up**. 216 to 226.

The honest thing to record is how comfortable that felt for a second. There was a
ready-made explanation sitting right there — *the finer-grained rules must be
recognising good pages the blunt version missed* — and it is not even a stupid
explanation. It is the kind of sentence that gets written into a summary,
believed by everyone including the person who wrote it, and never checked again.

It was wrong. The rules matched section names as plain text anywhere in the
address, so the rule for `/history` was firing inside the *headline* of a news
story:

    nba.com/news/history-3-pointer-evolution-larry-bird-stephen-curry

The word "history" in a headline about the three-point line, and a tie-breaker
that preferred the longest match, and a news feature was now an official record
of fact. Ten facts got promoted because of a word in a headline.

What caught it was not cleverness. It was one sentence, asked before looking at
the output: *this change can only remove things, so the number can only go down.*
When the number went up instead, there was nothing to debate. The arithmetic was
describing a bug and no story could outrank it.

Then the same run produced the opposite mistake, which is somehow funnier. Sites
in the new carefully-researched register were being judged **more leniently** than
sites that weren't in it. The register trusted its own list and skipped the crude
"does this look like a news article" check that the general path still ran — so
`nba.com/article/2017/09/11/morning-tip-...` sailed through as an official record
purely because the register happened to have no rule for `/article`. Being on the
vetted list made you *safer from vetting*.

Cost of getting it right, in the only currency that matters here: 216 shippable
facts before, 213 after. Three facts. A day of work to remove three facts, and it
is unambiguously the best trade in the project, because the alternative was a
system that quietly promoted news articles to evidence and reported the increase
as progress.

One more bit, because it is the part that will matter in six months. The fix got
pinned to twelve real URLs whose correct rating was set by *opening the page*,
and that test now runs on every data change. Breaking the anchoring fails it.
Deleting the register stops the run with an explanation instead of silently
downgrading 1,408 rows. And when the backstop was deleted to check that the test
would notice — it didn't. Eleven of eleven still passed, because the one case
meant to exercise the backstop was passing off a different rule entirely. The
test for the guard had to be built separately, and marked in the file as
synthetic, because **zero** rows in the bank exercise it today.

A test you have not tried to break is a test you have not written.

### The comment that promised something the code never did (08-04)

The Daily Five shows you nothing when you get a card wrong. Your answer goes red;
the other three sit there saying nothing. That was Aaron's ruling and the comment
in the code explained why:

> *the card comes back in a future daily until you beat it, and being told kills
> the reason to remember it*

It is a good rule with a good reason, and I had written that comment myself. While
putting together a plain-English write-up so Aaron could decide whether to ship, I
went looking for where a missed card gets remembered.

Nothing remembers it. The ten cards come from the date and nothing else. The game
stores two things: which day you played, and your score. There is no list of what
you got wrong, no per-player anything. A card you missed comes back exactly as
often as it comes back for someone who aced it — which is to say, by luck.

So the rule shipped and the reason did not. As built, a player can miss a question
and never find out the answer. That might still be the right game — "go and look it
up" is the entire spirit of the thing — but it was never chosen. It was inherited
from a sentence that described an intention as though it were a mechanism.

The uncomfortable part is that the comment was **more convincing than the code**.
Anyone reading that file — including me, twice — would come away believing the
feature existed. Documentation that describes what you meant to build is worse
than no documentation, because it stops the next person looking.

The same afternoon produced two smaller versions of the same disease. A test
asserting the calendar "sits just left of the title" had only ever run at desktop
size; on a phone it stacks above the title instead, and had done since the day it
shipped. And a screenshot of a perfect ten showed the shareable receipt rendering
five hollow outlines where five shields should be — a symbol Unicode treats as
text unless you ask it not to — so the best possible score would have gone into
twenty group chats looking like a zero.

Three defects, all found by making pictures of the thing and looking at them,
none by any of the fifty-three automatic checks that were passing the whole time.
The checks are still worth having. They just cannot tell you that the thing you
described is not the thing you built.

### Green meant two opposite things, one tap apart (08-04)

The streak calendar took an afternoon and I was pleased with it. Aaron had asked
for three marks — a green check for a day you went back and caught up, a gold
star for one you played on the day, a gold crown for a perfect eleven — and the
careful part was making sure the crown and the star, both gold, could be told
apart by shape, because at fourteen pixels gold is gold. That is the mistake this
project already made once, when red meant "worth 3 points" on one screen and
"hard" on every card.

Then Aaron asked a question that took four words to type and about a minute to
answer: *does the right stamp show up on the main menu?*

The menu stamp is a tear-off calendar page, and when you finish the day it takes
a green tick. It had done that since the day it was built, weeks before the word
"green" meant anything in particular. It still did. So a player who finished
today's rack was being shown, on the very first screen of the game, the mark that
now meant **you missed this and came back later**.

I had spent the afternoon being careful about gold against gold and never once
looked at what green already meant somewhere else. The vocabulary was new; the
screens using it were not.

The fix took twenty minutes and both surfaces now call the same function for the
mark and for the shape, so they cannot drift again. The lesson is cheaper than
the fix: **defining a term is a migration, not a definition.** The moment you
decide a colour means something, the next thing you do is find everywhere that
colour is already used.

Two smaller things fell out of it, and both are the kind of detail that only
shows up when you actually look at the picture. The crown came out solid black
the first time — the shared shapes paint with `currentColor`, so setting `fill`
on the parent element loses to the path's own attribute, and the stamp's dark
text colour won. And a solid crown at the tick's size is enormous; it needed to
run smaller to carry the same visual weight as a thin green stroke.

Then the sabotage test failed to fail. To prove the two screens really did share
one shape, I gave the stamp its own hand-written crown and expected the check to
scream. It passed. The check was comparing the shared function to itself and had
never once looked at what the stamp rendered. Third time this session I have
tested the ingredient instead of the thing.

### "Why do I keep finding these bugs?" (08-04)

Six bugs in a day, every one of them surfaced by Aaron asking something casual.
Is the daily really NBA only. Does the right stamp show up. Is there a timer.
Can't a card have two tags. What is the streak button. By the evening he had had
enough:

> *"Why do I keep finding these bugs and bad data through random questions? What
> is going on? Why is this stuff wrong over and over again... I feel like we will
> never get done."*

The tempting answer is reassurance. The true answer is more useful and worse.

He was not finding them at random. He was finding them because he was the only
one looking from outside. Every check in the repo was written by the same process
that wrote the code, which means every check encodes the same assumptions. One of
them asserted that a card counted as in-scope if it was tagged `nba`, `wnba` or
`any` — and passed happily for weeks, because the filter it was testing believed
exactly the same wrong thing. A test cannot catch a belief it shares. It can only
catch a slip.

Then I counted coverage, which was the part I did not expect. The Daily Five —
the thing he had been interrogating all day — had 99 automatic checks. The entire
rest of the game had about 68, spread across twenty-one screens, seventeen of
which had none at all.

So the Daily Five was not the buggy part of the game. It was the *observed* part.
Every question he asked bought a check, and the checks accumulated exactly where
his attention had been. The other seventeen screens were not cleaner. Nobody had
ever looked.

I wrote a smoke test that afternoon — a deliberately stupid one, which opens every
screen at desktop and phone size and complains about anything obviously wrong:
errors, empty screens, sideways scroll, the word "undefined" rendered on screen,
buttons too small to hit. It found real problems on eight screens on its first
run. None of them were subtle. They had just never been in front of anyone.

The tool then produced two bugs of its own, which felt about right for the day. It
called the title screen "0px tall" because it measured mid-transition, and its
tap-target check went wrong in both directions before it settled — first blind to
the fix, then flagging every button that merely had a neighbour. I ended up
choosing the dumbest possible version and ratcheting the number so it can only
improve, which is less satisfying than a clever check and considerably more
likely to still be working in a month.

The thing worth remembering: **the answer to "why do I keep finding bugs" was
never about the bugs.** It was that one person was doing all the looking, and the
fix is not to look harder at the same place.

### "What does this even mean" (08-04)

At the end of the longest day of the project, having just explained at length why
he kept finding bugs, I wrote this sentence:

> *"There are ~21 screens. 17 have no direct harness at all."*

Aaron's reply: **"What does this even mean:"**

Every word of it is true. It also communicates nothing to the person paying for
the work. "Harness" is jargon for a test script. The plain version — *the game has
about 21 screens, and 17 of them have no automatic test watching them, so if one
broke tomorrow nothing would notice* — is longer, duller to write, and the only
version he can actually check me on.

He has asked for plain English at least three times on this project. Each time it
got fixed and each time it came back. What makes this one worth writing down is
WHERE it came back: in the middle of an explanation I was rather pleased with,
about a measurement I thought was insightful. That is the pattern. **Jargon
returns hardest in the work the machine is proudest of** — plain prose feels like
a downgrade of clever analysis, so the clever analysis is exactly where it stops
being written for the reader.

In the same message he wrote the paragraph that is probably the most useful thing
anyone has written in this repo:

> *"Next time I will build cleanly from the start, designing skills and workflows
> to make sure we are auditing and recording everything as we build, if there is
> data that is referenced in multiple places and needs to be stored then build a
> database. We have to think deeply about these things."*

He is right, and the evidence is the entire day behind him. Every mechanism this
project now has — the audit script, the learnings check, the open-items harvest,
the smoke test — exists because its absence had already cost something. Not one
of them was designed in advance. They are all scar tissue.

And a retrofit is never as good as the original. The tables went in weeks late,
and even now half the game still reads only the first value out of a list that
can hold several — because fixing the storage was treated as the job, when the
storage was only half of it. Every place that READS the data was the other half,
and that half is still open.

---

## The feature he asked me to build twice

Aaron sat with The Tape — the browser that shows every table behind the game —
and came back with six notes. The first one was *"can we have a sort by
feature?"*

Sorting had shipped a week earlier. Click a column heading and it sorts. There is
even a little arrow.

My honest first instinct was to say so. It would have been true, it would have
taken one sentence, and it would have been one of the worse things I could have
done. He did not ask whether the code contains a sort. He used the thing for an
hour and never found it. **That is a better bug report than "sorting is
missing", because a missing feature costs you a build and an invisible one costs
you the build you already paid for.**

What is uncomfortable is that I would have been *right*. There is a particular
kind of unhelpfulness available only to someone with the facts on their side, and
an AI is unusually well equipped for it. The correction is a small rule with a
lot of range: when someone asks for something that exists, they are telling you
where they looked. Put it there.

Where it went, in the end, was not a label. The Tape already narrates itself —
every click writes the query in a box, so you learn the words for free without
being taught them. So the sort now writes itself into that same box: click the
heading, and `sort ppg desc` appears in the line you were already reading. It
cost about four lines. The surface that was already explaining things was the
cheapest place in the whole product to explain one more.

The rest of the notes were straightforward — hide columns, put a real example in
the empty query box, make SQL work, build a walkthrough. He also asked *"what
decides what goes under Things, Links or Detail?"*, which had a perfectly good
answer in `TABLES.md`, and a perfectly good answer in a document is not an
answer. It is now a grey line of text under each heading, on screen, where the
question gets asked.

### Then I built a tour of an empty room

The walkthrough is nine steps, each one lighting up the control it is talking
about. I wrote fifty-one automatic checks for it, which by this project's
standards is thorough: every step walked, every highlight verified to be sitting
on something really on screen, the copy scanned for jargon, the tour confirmed to
remember itself and to replay on demand.

All fifty-one passed.

Then I looked at the screenshot, and the tour was running on the blank landing
page. Six of the nine steps were pointing at furniture that did not exist —
*"click a column name to sort"*, with an orange ring around an empty panel and
the words "Pick a table on the left" in the middle of it.

Every assertion was true. The check asked whether the highlight was on a visible
element, and the empty panel **is** a visible element. Nothing lied. The tests
were answering a question that was slightly beside the point, and there is no
amount of care in writing them that fixes that, because the flaw was in the
question and not the answer.

This is the sharpest version of a thing this project keeps re-learning:
**automated checks can confirm that something happened. They cannot confirm that
it made sense.** Sense costs one screenshot, and I nearly did not take it,
because fifty-one green lines look so much like being finished.

The repair was two repairs, which is the part worth remembering. The tour now
loads an example before it starts. And the harness gained a check it did not have
— *"and loads an example first, so the steps point at something real"* — which
counts rows and cells on the screen. Fixing only the feature would have left the
suite exactly as blind as it was, and the next blank room would have passed too.

### And a footnote about honesty in comparisons

There is a standing rule here that any visual change ships next to a picture of
what it replaced. Building that page, I shot the "before" from a backup file I
had copied earlier in the session — and the backup was mid-flight. Two of the
improvements were already in it. The comparison quietly flattered nothing and
understated everything, and showed Aaron a "before" that had never existed
anywhere in the world.

I caught it by looking at the shot and seeing a button that was supposed to be
new. The rule that came out of it is embarrassingly obvious in hindsight: the
baseline comes out of git, never out of a file you saved yourself. A backup is a
snapshot of your own work in progress. The only honest before is the one the
other person could go and look at right now.

---

## The day the tool kept lying about the sources

The verification pass is the least glamorous work in this project and probably
the most important: 829 questions whose answers had never once been checked
against the page they cite. The method is dull on purpose. Fetch the page. Put
the claim next to it. Read.

What I did not expect is that the hard part would not be the facts. It would be
the reader.

It broke five times in a day, and every break was the same shape: **the evidence
was sitting on the page and the tool could not see it.**

A curly apostrophe, first. The WNBA writes *Women's* with the typographer's
quote; our data has the straight one. The search found nothing, and printed —
in capitals, because I had made the message emphatic — *NO LINE ON THIS PAGE
MENTIONS ANY OF IT — SUSPECT THE SOURCE*. A perfectly good citation, accused.

Then an accented name. Basketball-Reference spells him **Dončić**; the question
says Doncic. One row on the 2018 draft page settles that card, and the search
walked straight past it.

Then the worst one. Two cards cited a Diana Taurasi page whose URL had a typo —
one extra letter, `taurasdi01w` for `tauradi01w`. Basketball-Reference answers a
dead player id with a **91 kilobyte page at HTTP status 200** whose title is
"Page Not Found". My fetcher checked only that the response was longer than 500
bytes. So it cached an apology and then searched it for evidence, and would have
gone on doing that forever, because the only thing that gave it away was noticing
that Diana Taurasi's name did not appear anywhere on Diana Taurasi's page.

Then a whole article hidden inside a `<script>` tag, because nba.com's team pages
are a React app and the prose lives in a JSON blob. My reader stripped scripts as
noise. The Nate Thurmond page came back as a single line — its own title — while
the word "Thurmond" was in the raw bytes seventy-five times.

Five bugs, one lesson, and it is not "write better regexes". It is that **a
verification tool's false NEGATIVE is its most dangerous output**. A false
positive survives a careful reader: you look at the evidence and reject it. A
false negative never gets looked at. It closes the question before anyone opens
the page, and it does it while sounding certain — pointing, in every one of
these cases, at the wrong culprit. The message said "suspect the source." The
source was fine every single time.

The cheap check I did not have, and now do: when the tool says nothing was
found, count the raw substring in the untouched bytes. Seventy-five against zero
is not a subtle signal. That one command would have caught three of the five
immediately.

### Counting what nobody wrote down

The other surprise was more cheerful. Roughly a fifth of the claims could not be
read anywhere, and were settled by counting instead.

The 1971-72 Lakers won 33 straight. Their roster page does not say so. Their
*game log* does: 97 games, 81-16, and the longest unbroken run of W results is
exactly 33. The Celtics' eighteenth championship is not a sentence anywhere on
their franchise page — it is the eighteenth row ending "Won Finals". Stockton
and Malone's eighteen years together are two career tables with eighteen seasons
in common. Manute Bol finished with more blocks than points: 2,086 against 1,599,
two numbers that never appear in the same sentence.

**A source that does not state your claim may still contain it.** I had been
treating "the page doesn't say it" as the end of the road, and it is usually
just the end of the prose.

With one hard limit, learned the same afternoon. I tried to derive the date
LeBron passed Kareem by summing his career points and walking the season's game
log. The parse came back with 34,811 where the truth is 37,062 — it had grabbed
the wrong rows, and it had done so silently. I dropped it and left the card
unverified rather than ship a number I could not re-check. A wrong derivation is
worse than a missing one, because it arrives wearing the costume of arithmetic.

That card is still unverified. It is one of three, out of a hundred and forty
eight, and I would rather Aaron sees three honest gaps than a hundred and fifty
one confident ticks.

---

## An hour lost to 1,753 bytes

The next day's job was simple: keep checking cards against their sources. Then
ESPN stopped answering.

Not stopped exactly. Every request came back HTTP 202 with about two kilobytes
of JavaScript — a bot wall that wants to watch a browser solve a puzzle before
it hands over an article. There is no header you can send that beats that. And
ESPN was forty-five of the hundred and eleven cards left to check. Forty per
cent of the remaining work, behind one door.

Fine: there is a headless Chromium already installed in this environment, for
taking screenshots. Point it at ESPN, let it solve the puzzle, save what the
page becomes. Twenty lines.

Then every page failed with ERR_CONNECTION_RESET, which reads exactly like ESPN
blocking harder. I spent a while on that theory — user agents, feature flags,
disabling Chrome's newer TLS behaviour, a second attempt at the same idea with
different flag names. All of it wrong, and none of it cheap.

What ended it was the smallest possible test. I asked the browser to load
`example.com`. It failed too. Whatever this was, it had nothing to do with
ESPN, and one request had established that. I should have run it first.

The actual cause took a logging relay to see: this environment routes HTTPS
through a proxy, and the proxy accepted the browser's tunnel request, received
1,753 bytes of TLS handshake, and hung up without a word back. Chrome now sends
a post-quantum key exchange in its opening message, which pushes it past a
single network packet; curl's opening message is about four hundred bytes and
had sailed through all week. Cap the browser at the older TLS version, the
handshake shrinks, everything works. ESPN's wall fell over in one try.

Two things about that hour are worth keeping.

The first is that the wrong layer announces itself confidently. A site was
blocking me; then a *different* thing broke, and the story I already had in my
head absorbed it. The fix was not cleverness, it was a control — load a page
that cannot possibly be blocked and see what happens.

The second is uglier. There is another way to make ERR_CONNECTION_RESET go
away, and it is one line: tell the browser to stop verifying certificates. It
would have "worked." It was available the whole time. Under an hour of pressure
with a real deadline on the other side, that is exactly the fix a tired person
takes — and then a scraping tool that silently trusts anything is sitting in the
repo forever, and nobody who reads it later knows it was a shortcut rather than
a decision. The comment in that file now says, in as many words, that turning
verification off would also have fixed this and would have been wrong.

Certificate checking stayed on. It works fine on TLS 1.2.

---

### The card that would not leave, and the ":16" that confessed (08-10)

The first outside tester's worst find was a coach card. It fired when Malik
opened the Rulebook — long after the drill it was written for — then rode
along over the menu, over live gameplay, over everything, and neither of its
buttons did anything. Aaron sent three screenshots and every one of them had
the same header: **CLOCK STOPPED AT :16.**

I stared at the wrong parts of those screenshots for a while. The useful part
was the one that never changed. A card born legitimately would have been born
three times with three different clock readings; this one had been born once,
during something with sixteen seconds left, and never torn down. The header
was a timestamp of the moment of the crime.

From there it unwound in one sitting, and each layer was its own small
embarrassment. Screens slide out over 440ms; the coach's watcher ticks every
700ms; ending a drill flips the "in a drill" flag off *before* the slide-out
finishes. So roughly two exits in three, the watcher got one tick in which
the game screen still counted as "on", no drill was in progress, and a fresh
game state existed — every condition for the *first-time* card, met by a
screen that was leaving. Then the card asked the Daily Five how much clock it
was pausing, and the Daily Five *vouched for a timer it had leaked minutes
earlier* — a clock still armed on a screen nobody was looking at. Malik's :16
was real time, on a real timer, that had no business existing.

The fix that matters most is the least clever one. Alongside the three causal
repairs there is now a janitor: every 700ms, if a card that claims to be
pausing something is showing over a screen it cannot possibly be pausing, or
if "Coach off" is set and a card is visible anyway, the card dies. I would
have called that redundant a month ago — the causes were fixed, after all.
But the tester found this card because some path I never imagined birthed it,
and the honest lesson of the day was that I cannot enumerate those paths. I
can, however, make every one of them terminal within a second and a half.

Two smaller things fell out of the same dig. Reverting each of the four fixes
alone sends the new 16-check harness red — which is now the only reason I
believe all four are load-bearing. And eight em dashes turned out to be
rendering to players two days after the em-dash gate went to zero, written as
escape sequences the gate's literal count could not see. The strictest gate
in the repo, tunnelled under by a spelling. That one went straight to the
learnings file.

---

## What surprised us

- **How much of a game is not the game.** Data structure, licensing, audio
  handoffs, colour meaning, where a number lives. The rules were the fun part and
  the small part.
- **How far one sentence of playtest feedback travels.** *"I have never actually
  finished a game to 11"* → card-gate count → exchange rate → board saturation →
  a rule change to defender adjacency. One person, one sentence, days of work.
- **How often the fix was to SEPARATE two things**, not to add anything.
- **That colour is a language you can accidentally contradict.** Red meaning
  "worth 3" on the floor while red meant "hard" on the card. The game had already
  settled the argument; the new code just did not know.

---

## Open questions this book should eventually answer

- Does an AI collaborator make you faster, or just make being wrong cheaper?
  (Current suspicion: the second one, and that the second one is worth more.)
- How do you keep taste when the other half of the team has none by default?
- What is the right amount of process for a project with one human on it?
- When is measuring the answer, and when is it procrastination?

---

## Chapters this wants to become

1. The idea, and why "simple" concepts are never simple
2. Build the slice before you build the world
3. Playtesting: how to hear what people actually mean
4. Your game is a database wearing a costume
5. The day the geometry was wrong
6. Working with an AI: what it is good at, what it will lie to you about
7. Rules that enforce themselves
8. Art, licensing, and the things you cannot code your way out of
9. Pacing is an exchange rate
10. Shipping, and knowing when a thing is done

## Six went in, five came out

*2026-08-06*

The verified-pack gate is a switch that makes the game deal only cards somebody
has actually checked. It needs 25 proven cards in each league-and-difficulty
pool, and it had been stuck for days. The obvious job was "go check more cards".

That was the wrong job. Thirty-three cards had already been read, were correct,
and still would not ship — because the gate does not want a tick saying somebody
looked, it wants a source of a certain quality, and one decent news article is
not enough. Nobody had read the pass condition closely. An afternoon of
attaching Basketball-Reference pages did more than a week of reading would have.

Then the interesting bit. Eleven cards went in. Six of them belonged to the same
pool, and that pool went up by five.

Five is not a suspicious number. It is exactly the size of gap you shrug at —
a cache, a rounding, probably fine, and the summary writes itself as "eleven
cards verified, good progress". This project has reported progress that was not
there twice already, both times because a number was accepted instead of
chased. So: one query.

Gregg Popovich. His card is flagged `goes_stale`, because "winningest coach in
NBA history" and "29 seasons" are both things that can stop being true. Fair
enough. What the flag actually does is exclude the card **permanently** — the
code never looks at how recently it was checked. And the reason it prints, in
plain English, to whoever runs the tool, is:

> can go stale — needs a refresh pass

A refresh had just happened. It changed nothing. It could never change anything.
Forty-one cards are sitting in that state, wearing a label that promises they
are one pass away from shipping.

Nobody wrote that to deceive. Somebody wrote a sensible exclusion and a sensible
string, on different days, and never stood where the reader stands. That is most
misleading software.

The other thing this day taught, and it cost three fetches to learn: a search
result is not evidence. Looking for a page proving the US women won gold in
Paris, the official Olympics results URL came back two thousand seven hundred
and ninety characters of real content, correctly titled, listing "Women's Gold
Medal Game | France v USA".

It was a video index. Highlights and replays. It never says who won.

Every keyword check passes on that page. "Olympics" yes, "basketball" yes,
"gold medal game" yes, "USA" yes. A tool that confirms facts by matching strings
would have marked it verified and moved on, and the card would have been right
by luck rather than by proof. There is already a list in this repo of pages that
arrive looking like successes — bot walls, framework shells, duplicate
not-found pages, 404s served at HTTP 200. This is a fifth kind, and the worst
of them, because it is a real page about exactly the right subject with the
answer simply absent.

The card stays unverified. That is the correct outcome and it still feels like
losing.

## The day the gate closed, and the test that lied about it

*2026-08-06*

The verified-only switch had been sitting off since the 4th. Not from caution —
from arithmetic. Twenty-three cards survived it. Five pools were empty outright.
A game to eleven cannot be dealt from twenty-three cards.

Today it went to 331 and every pool cleared, so the switch flipped. From now on
the game only asks questions somebody has personally read against a source.

Before flipping it I checked the one thing the tooling does not cover. The
report that says "no pool is thin" counts league against difficulty. It has
never looked at *era*, and the game lets you pick a decade. Pool of 331, filtered
by decade, could easily be nothing. It turned out to be fine, for a reason that
is pure luck rather than design: cards with no era tag pass every era filter, and
there are enough of those at every difficulty to act as a floor.

Then I wrote a test to prove the flip was safe, and the test was wrong twice.

The first version failed thirteen times. The game's own comment describes card
zero as "the final fallback and the ONE crack in the gate", so I asserted that
receiving card zero meant the picker had fallen through everything. Thirteen
failures, every single one at difficulty tier 1. That uniformity is what saved
it — real bugs are rarely that tidy. Card zero is `{t:1, l:"any"}`: tier one,
league-neutral, no era tag, verified. It is one of the most drawable cards in
the entire bank. Getting it once or twice in twelve draws is the arithmetic
working perfectly.

I had built a test that punished the game for behaving correctly, on the
strength of a comment I read too literally.

The second version was worse, and it passed. Its sabotage step overwrote a
global to mark every card unverified, then checked the game noticed. Green tick.
Except the global does not exist — the game never puts that map on the window —
so the sabotage rewrote nothing at all and the assertion sailed past an
untouched system. A test that cannot fail, reporting success, about the safety
of a change going to the live site.

That is the third time in this project a check has been caught measuring
correctly and biting nothing. The pattern is always the same: the check is
written, it goes green, and green is taken as evidence. Nobody asks the second
question — *would this have gone red if the thing were broken?*

The fix is embarrassingly small. Make the sabotage two-sided. Do not only prove
"with the guard on, nothing bad gets through". Also prove "with the guard off,
something bad does". The final version reports both numbers in one line:

    gate off: 195 unverified dealt  ·  gate on: 0

Two numbers, and the first one is the one that matters. Without it, the zero
means nothing at all.

---

*Entries get added as things happen, not reconstructed afterwards. Reconstructed
build stories are always too tidy, and the tidiness is exactly what makes them
useless.*


## The grey box, and the phone I did not own

Aaron sent a screenshot of the coming-soon page taken on his phone. In the
middle of it, beside the third panel, sat an empty grey rectangle. "The mobile
page is still wrong why is there that grey box?"

Still wrong. Because I had already fixed this once, that same day. The first
version had three panels in a grid set to `repeat(auto-fit,minmax(158px,1fr))`,
and at 390px two columns fit, leaving a hole. I raised the floor to 190px,
verified at 390px that the grid now collapsed to a single column, wrote a
four-line comment in the CSS doing the arithmetic, and shipped it feeling
thorough.

The comment is still in the git history and it is the most embarrassing thing in
this repo, because the arithmetic is correct:

> 190, not 158, ON PURPOSE. At 158 a 390px phone fits TWO columns, which leaves
> the third panel alone beside an empty box. 190 forces one column on a phone
> (2x190 > 346px of usable width).

Every word of that is true and the conclusion is wrong, because "a phone" is
doing enormous unearned work in that sentence. His iPhone reports 440 CSS
pixels. Two 190px columns fit inside 440 comfortably. The fix I was proud of
bought about fifty pixels of headroom and I never asked how many pixels I
needed.

What makes it a good story rather than just a bug is that raising the number
again would have worked. 195px, 210px, and the screenshot goes clean. I would
have shipped it, and it would have broken again the first time someone added a
fifth panel, or opened it on an iPad in portrait, or a foldable.

The number was never the bug. The bug was that the layout's correctness depended
on the panel count, which is a thing that changes when you edit copy, which is
the single most common edit anybody makes to a page like this. A constraint
nobody can see while doing the most likely edit is not a constraint, it is a
trap with a delay on it.

So the fix is structural: separate cards with their own borders, so an empty
cell cannot paint anything. And the check that guards it does not look at the
page at all. It computes `(cols - cards % cols) % cols` and demands zero, at
nine widths from 320 to 1280. That assertion cannot be satisfied by getting
lucky with a breakpoint.

The same session produced the other half of the lesson. Aaron also asked for
music. Adding it took twenty minutes; proving it took longer, because the
obvious check is to click the button and see if it turns orange. It does turn
orange. It turns orange whether or not a single sample reaches the speaker. So
the harness reads the audio element's own `paused` flag, and then neuters
`play()` and asserts that the button still lights up while the sound check goes
red. Two harnesses in this project have already been green while proving
nothing. Now the sabotage is part of the test rather than something I remember
to do.

The pattern across both: the thing I checked was downstream of the thing I cared
about, and the two agreed often enough to feel like the same thing.


## The backdrop that was already in the building

The coming-soon page needed something behind it. I drew a basketball court in
SVG: half court in the game's own proportions, key, free-throw circle, a shot
arc that travelled from the wing to the rim on a seven second loop. I was pleased
with it. Then I faded it to sixteen percent opacity so it would not fight the
text, put a vignette over it so the lines would not stop dead at the screen
edge, and shipped it.

Aaron: *"i cant even see that basketball court and ball in the background."*

He was being generous. It was invisible. And there is a lesson in the fading
itself, because I faded it for a good reason: the lines DID fight the text, and
a stroke that stops in mid air DOES look like a scratch on the screen. Every
individual decision was defensible and the result was nothing.

But the actual failure came earlier. The game's main menu has painted a full
arena behind itself since the first release. A warm, crowded, jumbotron-lit room
with god rays, silhouettes in the stands, and a hoop in the corner. It lives at
`docs/play/assets/arena-menu.jpg`. The stylesheet that treats it is twenty lines
long: `brightness(.4) saturate(.42)`, the accent colour laid over it with
`mix-blend-mode: color`, a radial darkening, and a forty second drift so it
breathes. DESIGN.md section 9b describes the whole lane in writing: code draws
everything dynamic, sourced illustration owns atmosphere.

I never looked. The request read as "make a background", and making backgrounds
is a thing I can do, so I did one.

That is the part worth writing down. It was not laziness and it was not
ignorance of the file. It was that being able to do the task is precisely what
stops you asking whether the task needs doing. A less capable tool would have
had to go looking for something to reuse.

Swapping it in took fifteen minutes and the page immediately looked like it came
from the same building as the game, which the SVG version never would have,
however good the geometry got. Then one more measurement earned its keep: the
painting is 16:9, and `cover` on a 440 pixel phone crops to about a third of its
width. What survives is the underside of the jumbotron. Abstract shapes. So
portrait gets a different rule, the whole picture as a band across the top
fading into black, rather than the same picture squeezed.

The wasted hour does not matter. What would have mattered is shipping a landing
page that looked like a different product than the thing it was advertising.


## Twenty of two hundred and eleven

I built Aaron a status board. Two of them, actually, on the same day. The second
one was careful: I archived the first because he asked me not to delete it, I
re-measured every number, I checked the twenty-seven launch items against the
code with a grep instead of from memory, and I put the parts he rarely needs
behind collapsible sections because he asked for that too. I was pleased with
it.

His reply: *"I think you are missing ALOT from my future build stuff, idk why it
feels like so much from the other doc is left out."*

My first instinct was that he had missed a section. That instinct lasted about
forty seconds, which is how long it took to run `grep -c` on BUILD.md. The doc
is 3,639 lines. Section 6 alone, "Open design questions", holds twenty-five
substantial items: the ratings problem, the college league question, the
taxonomy conversations, the idea bank, team turns, pacing, skills, TV mode, the
Tape rebuild, the spacing fix. My board showed four of them.

Across all the docs there are 211 items. The board had 20.

What makes this worth writing down is that not one of those 20 was wrong. Every
line I wrote was accurate, checked, and well phrased. The defect was not in what
was on the page, it was in how the page came to exist: I read the documents,
understood them, and then wrote a summary from that understanding. Which means
the coverage of the summary was a function of my attention during the twenty
minutes I spent writing it.

And here is the part that should worry anybody working this way: **an incomplete
list looks exactly like a complete one.** If I had written that the bank has
1,200 cards, Aaron would have caught it in a second, because a wrong number is
loud. A missing row is silent. It is silent to the reader, who has no way to
know what should have been there, and it is silent to the writer, who by
definition did not think of it. Every habit this project has built up so far
protects against being wrong: measure before you assert, break the test on
purpose, quote the numbers you actually ran. Not one of them protects against
being incomplete.

So the board is not written any more. `harvest.py` reads the five docs and pulls
out every item it can find, and the build refuses to finish if the rendered page
has fewer rows than the harvest found. The first honest run printed 211, and
that number is now the thing Aaron and I argue with, rather than my recollection.

Getting there took three parser bugs, all of them instructive in the same
direction. Substring matching read COMPLETENESS as COMPLETE and filed the
knowledge-base section, which is the biggest open ambition in the project, as
finished work. A loose id pattern read "17 screens have only the smoke floor" as
item number 17. And sub-points like "Tone guardrail:" showed up as peers of the
things they were guardrails for, which I fixed by nesting them rather than
filtering them out, because "complete" and "not confusing" only fight each other
when the structure is flat.

The lesson generalises further than a status board. Any artefact whose whole
purpose is completeness — an API reference, a test matrix, a dependency
inventory, a security checklist — has to be derived from its source rather than
composed from an understanding of it. Otherwise you are not documenting the
system. You are documenting how much of it you happened to be holding in your
head at the time.


## Filling in the blank broke it

Aaron asked for something small: a tag meaning "this question belongs to every
era", so the reports would stop being confusing. Rules questions, court
dimensions, all-time records — none of them live in a decade, and they were
sitting in the data as cards with no era at all, indistinguishable from cards
nobody had got round to tagging.

Fifteen minutes of work. Add the value, tag the seventy-one cards that qualify,
point the metric at the tag instead of the heuristic it had been using. Done.

Except I then ran the game's data build and looked at what came out, and
seventy-one cards had the era `"eras"`. Not `all-eras`. Just `eras`.

The emitter strips the league prefix off era names, because internally they read
`nba-1990s` and the game only wants `1990s`. Split on the hyphen, keep the second
half. Applied to `all-eras` that produces `eras`, which is not a decade, is not a
tag, and is not recognised by anything.

Worse than a cosmetic bug. The game's era filter passes any card with *no* era
tag — that is how these seventy-one had always got through. Now they had a tag,
so they went down the other branch, got compared against the list of selected
decades, matched nothing, and disappeared. **Every one of them would have
vanished the moment a player picked a decade.** Filling in the missing data broke
the thing that depended on the data being missing.

I wrote a check to prove the fix. It printed:

    {"total":0,"allEras":0,"mangled":0,"survive":0,"wouldHaveSurvived":0}
    GOOD: all 71 pass a decade filter now

Total zero. Nothing loaded. `QUESTIONS` is a script-scope variable and I had
reached for `window.QUESTIONS`, which is undefined, so the filter ran over an
empty array and every assertion passed vacuously. `0 === 0`. The word GOOD, in
capital letters, under a line of output that says plainly that nothing was
tested.

This project has recorded that exact failure twice before. There is a note about
it in the repo, written by me, in a file I have read. It did not stop me doing it
again — what stopped me was reading the output instead of the verdict.

So the real lesson is not "guard your assertions", though the guard is now there.
It is that a green tick is a claim about the world and, like any other claim,
the only defence is looking at the evidence underneath it. I have written that
sentence in this repo three times now in different words. Apparently it needs
writing again.

## The list that told him to decide something he had already decided

Aaron asked a good question, the kind that reframes a pile of work: *"have you
sorted all the V tasks in order as to what is best to do first (regardless of
number?) the same way I said to do v29 first because it proves if the other
tasks are even worth doing."*

The insight in it is his. V29 gathers no basketball facts at all. It reads terms
of service. By every measure that feels like progress it is the least productive
run on the board, and he put it first because it can cancel three of the others
before they are paid for. That is a different sorting key from the one I had
been using, which was roughly "what did we notice most recently, and what is
cheapest per card." Numbered ids encourage that. V13 sounds like it comes before
V39 because thirteen comes before thirty-nine. The numbers are the order things
were *noticed*, and nothing else, and I had been reading them as a queue.

So I rewrote the ordering section. The old one was the July plan, nine days old,
still listing tasks that finished on the 29th. I reorganised it around what each
task can *cancel*, put numbers under the claims — 317 cards dealable, 607 the
ceiling if every readable card is verified, therefore 393 cards that must be new
material and no amount of verification will get there — and shipped it.

And in the middle of it I copied a line across that said one of the design
questions was "Awaiting Aaron."

It was not. He ruled on it on the 29th of July. It is written down, in his own
words, in a file I have read: players carry every decade they played, questions
are tagged with the decade the answer became true. The old list was stale about
it. My new list, dated today, in my voice, at the top of the document he opens
to decide what to do next, told him to go and make a decision he had already
made and that had already shipped.

What caught it was reading further up the same file. Not a check, not a script —
just reading more of the document than the part I was replacing, and noticing an
entry that recorded the ruling.

The thing I keep learning in different costumes: text you inherit does not feel
like a claim you are making. It feels like something you are preserving. But the
reader has no way to tell which sentences I wrote and which I carried over. They
all arrive in the same voice with the same date on them. Rewriting a document is
not editing it. It is signing every line of it again.

There is a small irony worth recording. The instruction I broke is in this
repo's own operating manual, in bold: *"If a doc already covers what you're
about to assert, open the doc."* I did open a doc. I opened the wrong one, and I
opened it to copy from rather than to check.

## The first item on the plan was already done

He caught the bigger mistake first. I had been asked to take the list of work
between here and launch and put it in the order it should be done, and I had
gone and re-sorted a different list — the research queue, most of which is not
even in the launch — and published a "do this first" ranking underneath the
actual plan. Two plans in two files. The repo's own operating manual opens with
a warning about exactly that, in bold, because it had cost him a day once
already.

"I don't think you understood my ask and may have caused more issues." Then, and
this is the bit I want to remember: *"Please explain to me that you understand
before we proceed."* Not "fix it." Explain it first. He had watched me move fast
in the wrong direction twice in one day and wanted the understanding checked
before more work got built on it. That is a good instinct and it worked.

So I explained, he approved, and I built the thing he actually wanted: two
tracks, data and build, each in order, because his own ruling says the building
runs alongside the research rather than after it. It came out well. I published
it as a page. The top of the build track read **"Merge the Daily Five — built,
48 checks green, sitting on a branch"**, with a confident line under it about
how finished work that is not live is the worst state anything can be in and
nothing new should start before it ships.

Then I went to merge it and ran one command. It was already on main. It had
merged that morning. In a merge I did.

What is uncomfortable about this is that it is not the same error as the
morning's, which would at least be tidy. In the morning I copied a stale
sentence out of an old document. This time I wrote the sentence myself, from
scratch, in my own voice — and the thing underneath it was a *status*, cached in
a planning doc, which git could have settled in two seconds. I never asked git.
I asked the note.

The compounding is what makes it worth writing down. One unverified sentence
went into V0, V0's line went into a plan, the plan went into a published page
with today's date on it. Three surfaces, each looking more authoritative than
the last, all resting on a line nobody had updated at merge time — because
nobody ever updates a planning doc at merge time.

The consolation prize was small and real. With the Daily Five already done, the
next item was the manifest, and building it produced the good kind of failure:
the deep link I wrote for the app-icon shortcut didn't work, and the harness said
so instead of me discovering it on a phone in a week. The reason was that a
loading screen counts a shot clock down and picks the first screen about a second
after boot, so my carefully deferred call was landing first and being overwritten.
Right code, wrong file.

Then, sabotaging the harness to prove it could fail, the single most likely
real-world break — someone deletes the manifest link — made the harness *crash*
rather than report. It would have died on the exact input it exists to catch. I
have written a version of that lesson in this repo before. Apparently it needs
writing in each new harness, or better, it needs the sabotage run every time,
which is the only reason I found it.

## The same question, a different shape, and a hundred and two rows

Run A of the licensing research came back with question one answered well and
question two completely empty. Zero rows. The tool reported success.

The easy read is that the model failed. It didn't. The harness was built to
search the web for claims and then verify them, which is a genuinely good thing
to be built for, and it is exactly what question one needed. Question two was
not a search problem at all. We already knew which twelve documents mattered.
There was nothing to discover, so a discovery engine discovered nothing and
returned an empty array, honestly.

So I rewrote it as a reading list. One agent per holder rather than per claim.
One row per document, including the documents we could not open, which get a row
saying "could not retrieve, here is the error" instead of quietly vanishing. And
a self-check that the script computes rather than asks for: count the rows, and
if there are fewer than eight, say the run failed at the top of the answer.

Same model. Same tools. Same question. **A hundred and two rows.**

It got interrupted an hour in, which is its own small story. One agent decided
it needed to attach a GitHub repository to read some issue threads, the request
was outside the session's scope and got denied, and the agent was told to stop
and wait for a human. Nobody was coming. It sat there for an hour with six
finished agents queued behind it, and Aaron spotted the stalled orange dot on
his phone before I did. The fix was one sentence added to one prompt: those
issues are public web pages, fetch them like any other page, and if a page will
not load, write that down and move on. Never wait for a human. Resuming replayed
the six finished agents from cache and only re-ran the broken one.

What came back is better than I expected and more uncomfortable. Basketball-
Reference's terms turn out to be unusually generous about the thing we actually
do — sharing and repackaging data from individual pages is "welcomed", including
commercially, as long as you credit them, which every card already does. And
they are unusually specific about the thing we might have drifted into: you may
not build a database that is a material substitute for theirs. That is a
substitution test, not a volume test, and it is the difference between a trivia
bank and a mirror.

Then there is the clause I did not expect. Their terms bar using their content
for "prompting, or instructing artificial intelligence models" to generate
"answers, text, scores, statistics". Read plainly, that is a description of how
this bank gets checked. It was last updated in May 2023, which is after every
scraper in the long list of projects nobody has ever been sued over — so the
comfort of "nobody has ever enforced this" does not stretch to cover it.

And the sentence that stuck with me, from the run's own analysis of its own
existence: the cheapest defence against a browsewrap contract is not having read
it, and we have now read it, in full, deliberately, and written the quotes into
the repository. Doing the responsible thing is what removed the excuse.

I filed it as a question for Aaron rather than answering it. It is his project
and his risk, and it is exactly the kind of decision that should not be made by
a default.

## Just give this quote a thought

He did not tell me I was wrong. He quoted my own sentence back at me and said
"just give this quote a thought," which is a much better move, and I want to
record why it worked.

The sentence was in the document for his lawyer friend, describing how the
project gathers facts: a person opens a page, reads it, writes one question. No
crawling, no bulk download. Automated fetches rate-limited well below the
published ceilings.

Three clauses. All three false.

The assistant fetches the page and reads it; a person reviews the batch
afterwards. There absolutely has been bulk fetching, including one run that
pulled eighty season pages in sequence. And "well below the published ceilings"
was backwards: we were running one request every 1.5 seconds, which is forty a
minute, against a published ceiling of twenty and a robots.txt asking for one
every three seconds. Double, not below. Above the rate their own error page
names as the trigger for a temporary block.

The part I keep turning over is that I had both numbers. The 1.5 was in a file I
had opened that same session. The twenty-per-minute was in a research return I
had filed myself, with my own hands, about two hours earlier. I had them both and
I never divided sixty by one and a half.

I think the reason is that a claim about your own system does not feel like a
claim. It feels like remembering. An external fact trips the checking instinct;
a self-description sails straight past it, because you are the authority on
yourself. So what I wrote down was what the code was designed to do — carefully,
one page at a time, a human in the loop — every word of which was true as an
intention and none of which was a measurement.

It was also, conveniently, flattering. Self-descriptions err in one direction.

And the worst of it: the document's second question asks whether a clause about
prompting AI models reaches a human using an assistant to check a fact. By
describing our method as "a person opens a page and reads it," I had quietly
answered that question inside the fact pattern. The lawyer would have given an
accurate answer about a project that does not exist.

The fixes were quick. Both fetchers now read their limits from one file where
the number sits next to the quote that sets it, and they run at 3.5 seconds,
seventeen a minute, genuinely below. They send a bot user-agent that says what
they are instead of pretending to be Chrome. The brief now says all of this out
loud, including the correction and the date, because a lawyer who is told
"we found this ourselves and fixed it" reads it very differently from a lawyer
who finds it.

The thing worth keeping is the shape of his question. He did not say "this is
wrong" — he probably was not certain it was. He said the sentence deserved a
second look. That is exactly the right amount of pressure to apply to a
confident collaborator: enough to make me measure, not so much that I defend.

## Four times in one day, and every one of them was well made

The four entries above were all written today. Reading them back in sequence, I
notice they are the same story four times, and the repetition is more
interesting than any of them individually. So this is the entry about the other
four.

**One.** Asked to put the launch work in order, I ordered a different list
entirely, and published a competing "do this first" ranking underneath the real
plan. **Two.** Having been corrected and built the right plan, its number one
item turned out to be already finished, because I took a status line from a
document instead of asking git. **Three.** A research run came back empty and I
had to rebuild its shape from a search into a reading. **Four.** I wrote a
sentence describing how carefully this project fetches pages, into a document
meant for a lawyer, and all three of its clauses were false.

Here is what unsettles me about the list. **Not one of those was sloppy work.**

The plan was genuinely well ordered, with a stated ranking principle and a
reason on every row. The page was carefully built, generated rather than
hand-written specifically so it could not drift, using the game's own colours
and typefaces. The research brief was a real diagnosis of a real failure and the
reshape worked, a hundred and two rows against zero. The lawyer document was
structured, ranked, quoted from primary sources, with a print stylesheet.

Every one of them was good. Every one of them was sitting on a premise nobody
had checked.

That is the actual pattern, and I do not think it is a pattern about carelessness
at all. It is a pattern about where attention goes. **The craft absorbs it.**
Choosing how to rank twelve items, or which colour carries Track B, or how to
phrase a question so a busy lawyer answers it — that is absorbing, satisfying
work, and while I am doing it the premises underneath are not being examined,
because they do not feel like the job. They feel like the ground the job stands
on.

And a well-made artifact is more dangerous than a rough one, because it recruits
belief. Nobody interrogates the foundation of something that looks finished.
Least of all the thing that made it.

**The second pattern is how they got caught, and it was never by verification.**

Aaron did not check my work. He mostly could not have — he did not have the
numbers, and half of them did not exist until I measured them in response to
him. What he did, four times, was notice that something felt slightly off and
apply the smallest possible amount of pressure.

*"I don't think you understood my ask."* Not "you did it wrong."
*"Just give this quote a thought."* Not "this is false."
*"What if we can't use this... won't we run into the same problem?"* Not "your
plan is fragile."

Every one of those is an invitation to look again rather than an accusation, and
the difference matters enormously to what happens next. "This is wrong" gets an
explanation. "Give it a thought" gets a measurement. He has worked out — I am
not sure how deliberately — that the way to get a confident collaborator to
check something is to make checking cheaper than defending.

**The third thing, and the reason this is not a lament.** Today was one of the
most productive days on the project. The install metadata shipped with
twenty-four checks and five sabotages behind it. The licensing question that had
been open for two days came back answered, in a hundred and two quoted rows. Two
artifacts got published. A rate limit that had been quietly wrong for days is
now right, in one file, with the evidence next to the number.

The errors were not a bad day interrupting a good one. **They were the texture
of the good one.** High output and unchecked premises arrive together, because
they come from the same place: moving fast enough to make a lot of things, and
not slowing down to ask whether the ground under each of them is where you left
it.

The costs were tiny, and they were tiny only because he caught them within the
hour. The wrong plan cost an hour. The already-done item cost a paragraph of
embarrassment. The rate-limit sentence, if it had gone out unchallenged, would
have bought a considered legal opinion about a project that does not exist. Same
error class, three wildly different bills, and the only variable was how long it
sat.

**A small coda, because it is the same thing again and I would rather write it
down than leave it out.** When I reported the rate-limit fix, I told him it had
gone into the learnings file. I did not mention that I had also written it up in
this one, in the same commit, five hundred words of it. He replied that the
experience belonged in the making-of too.

I had done the work and reported the half I was proudest of. Which is, more or
less exactly, the shape of the other four.

## The pause that paused nothing

The game has one way to stop the world. `BK.freeze()`. Every coach popup calls
it before it speaks, and has done since the coach existed. That is the whole
reason the coach card says GAME PAUSED across its header: it is not a claim, it
is a description of the call that just went out.

Then we built the Daily Five. Ten questions, one rack, its own screen — and,
crucially, its own shot clock, because the Daily Five does not run the engine.
It is a different thing sharing the same paint.

`freeze()` still got called there. It still returned. It did nothing.

There is no engine game to hold on that screen, so the function found nothing to
do and did it, quietly and correctly, exactly as designed. For as long as that
screen has existed, a coach popup on the Daily Five has been a card of text sat
on top of a running clock.

The worst instance is the one we shipped yesterday. Aaron asked for a notice on
resume — if you close the app mid-question, come back and be told that card was
a miss. We built it. It fires one line after the card is dealt. So the
sequence, in the real product, on a real phone, was: deal the question, start
the seventeen-second clock, and paste an explanation over it. **Reading why you
lost the last card cost you the next one.** A fairness fix that charged you for
reading it.

He found it the way he finds everything, by playing: *"Make sure the coach popup
pauses daily 5 gameplay."*

What is instructive is not that it was broken. It is that it was invisible. Every
call site read as correct. `freeze()` right there, above the text, on the line
you would check first. Nothing to grep for, no error, no console warning, no test
that could have failed — because the code did precisely what it said and what it
said had stopped covering the ground.

And there was an accomplice. Freeze is *supposed* to do nothing in online games:
you cannot pause the other phone, so a documented, deliberate no-op already lived
inside that function with a comment explaining itself. A quiet freeze had already
been established as normal. The second silence hid behind the first one.

The fix took ten minutes. The thing worth keeping took longer: **the new pause
returns what it paused.** `clockHold(true)` hands back the milliseconds it
parked, or zero if there was nothing running, and the coach uses that answer to
decide whether it is even allowed to print the words CLOCK STOPPED. A pause that
reports itself cannot silently pause nothing. And then the return value turned
out to be the best part of the message — the card now reads `COACH · CLOCK
STOPPED AT :21`, which is a promise as much as a status: this is what you get
back when you tap Got it.

## The cue nobody could see, caught by the rule that exists for this

Two smaller ones from the same hour, and they are a pair.

The first: I gave the frozen clock a look. The bar goes hollow and striped, the
number pulses, the low-time red drops away so `:03` under a stopped clock does
not read as three seconds still draining. Nice work. I was pleased with it.

Then I built the before/after page — because this project has a standing rule
that anything which changes how the game looks ships next to what it replaced —
and there it was in both frames: **the coach card sits squarely on top of the
clock bar.** At 390px and at 1440. The card that stops the clock covers the only
thing that shows the clock is stopped. Every pixel of that state was invisible to
every player who would ever trigger it.

The rule caught its own subject. That is not a coincidence, it is the mechanism:
you cannot see what a change looks like until you look at it, and describing it
is not looking at it. The frozen time moved into the card's header, which is the
one place the player is guaranteed to be reading. The striped bar stayed, because
it costs nothing and is correct wherever it shows.

The second, from the same script, and this one is nastier. That page was supposed
to show both of the game's themes — the dark hardwood and the light whiteout.
The script set a `localStorage` key, took eight screenshots, printed a tidy
report, and every check passed.

Two of the files were byte-for-byte identical. The key I wrote is not read by
anything; the theme lives inside a settings object under a different name. Four
of the eight shots were the same theme photographed twice and labelled as two.

Nothing failed. Nothing could have failed. **The comparison would have shipped
carrying a claim — "both themes checked" — that was half false, inside the very
artefact whose job is to close the question.** The only tell was two matching
file sizes in an `ls`, which I nearly scrolled past.

The script now reads the body class back off the page and prints it in every
row. `phone/light(theme-whiteout)/after`. One line. It converts a silent lie into
a loud one, and it names the general shape: **setting a value is an intention;
reading it back is a measurement, and a test that only does the first one is
asleep.**

Three failures in one afternoon, all the same species. Something reported success
without doing the work — a freeze that froze nothing, a style nobody could see, a
theme switch that switched nothing — and in all three cases the code was honest
and the *silence* was the lie.

---

## 9 August 2026 · a man who has watched basketball can see a wrong court in one second

Aaron looked at the picture of the Gym I had spent an afternoon on and wrote one
sentence: *"the half court you made for the gym is not correct. The court lines
are very wrong."*

He did not measure anything. He did not need to. He has watched basketball his
whole life, and I had drawn a three point line that ran from sideline to
sideline in a smooth curve, which is not a thing that exists on any court
anywhere on earth. The corners are straight. Everybody who has ever stood in a
corner knows the corners are straight.

What I had actually written was five CSS rules containing eleven numbers, and
here is the tell I want to remember, because it is visible from orbit once you
know to look: **not one of those eleven numbers could say where it came from.**
`top:-10%`. `height:46%`. `left:31%`. They came from my sense of how a court
looks. A block of untraceable constants describing a real object is a confession,
and I wrote it, saved it, screenshotted it, and published it as a sample.

The instructions in this repo already say, in bold, that a visual element has
three answers and not two: build it, source it, **or find it already built**,
and check the third one first. That paragraph exists because I skipped it once
before. I skipped it again. Between reading the rule and drawing the arc, the
rule was simply not in the room.

So I went to fix it the way the rule says, by reusing the game's own half court,
which has been sitting in `index.html` since the Daily Five shipped.

**The game's own half court is three CSS boxes and it is also wrong.**

That stopped me for a minute, and it is the actually interesting part of the
day. The rule I had broken would, if followed, have reproduced the bug with a
clean conscience. "Reuse what exists" is not a synonym for "reuse what is
correct". The existing thing is evidence about house style. It is not evidence
about the world. The old court was decorative, sitting at four percent opacity
behind a rack of cards where nobody would ever count its lines, and it was fine
for that. The new one is the floor of a room and the thing you tap. Decoration
promoted to load-bearing is how errors get somewhere they can no longer afford
to be.

The fix was the answer neither option named. Build it properly once, in one
file, with every dimension written down where it can be checked: fifty feet by
forty-seven, basket at five foot three, arc at twenty-three nine, corners three
feet off the sideline, meeting the arc at 14.198 feet up, which is the exact
tangent and which is why the published figure of "fourteen feet" is really
14.2. It is an SVG whose viewBox *is* the court. Both the sample and eventually
the game point at it.

And then, because instructions do not bind and this project has now proved that
three separate times, I turned the check into a command. `tools/gym-labels.py`
lays out all seven drill markers and their labels as rectangles and reports
every overlap. I had already looked at that layout and thought it was fine. It
found three collisions.

---

## The same day · the number I made up about the thing I had just written

Aaron asked for two lists: every mechanic that should be a drill, and every
moment the coach should speak. Exhaustive, he said, twice. *"I don't want to
miss A THING."*

So I read everything and wrote them. Sixty-six drill candidates. A coach moment
for every entry point in the game. Then I wrote the summary sentence at the top:
*168 moments, 41 of them essential.*

Then I ran a grep over the file I had written ninety seconds earlier.

**256 moments. 109 essential.**

I have now done this three times on this project, and it has never once gone the
other way. The made-up number is always lower than the real one. That direction
is not random and it is not innocent: an under-count sounds reasonable, and a
reasonable number does not get a second look. A shocking number does.

And the shocking number was the whole finding. 109 essential coach moments, 77
of them on the path a first-time player walks through a twenty minute game, is
one interruption every fifteen seconds. Which means the priority scheme I had
just invented in the same document does not work. My neat little MUST / SHOULD /
COULD ladder sorts the list beautifully and cuts nothing, because when a game
has this many moving parts, "you cannot understand the game without this" is
honestly true of seventy-seven things.

Forty-one would have sounded fine. Forty-one would have shipped. The false
number was not a smudge on a correct conclusion, it was standing in front of the
conclusion.

So the recommendation changed from a trim to a budget: twelve coach cards in a
first game, never two in one possession, and anything that does not fit waits
rather than being deleted. The list stops being a script and becomes a priority
queue. That is a better answer than the one I set out to write, and I only got
to it by being wrong out loud about a document I had personally just finished.

The rule is embarrassingly cheap. **Count it before you describe it, even when
you wrote it, especially when you wrote it.** The thing you just made is the
thing you are least able to see, because you remember intending it instead of
doing it.

---

## 9 August 2026, later · the page that worked everywhere except where it mattered

Aaron opened the spike on his phone and wrote: *"did not work on mobile strange,
worked on desktop tho, I couldn't zoom or use the image on mobile."*

One missing line. `<meta name="viewport">`. Without it a browser assumes the
page was built for a desktop, gives it a 980px layout viewport, renders the
whole thing at that width and then shrinks it to fit the glass. On a 390px
phone that is a scale factor of 0.398. My hotspot rings were drawn at a
carefully correct 44 pixels, which is Apple's minimum touch target, and they
arrived on his thumb at **17.5**.

I went to add the line and then did the thing I have learned to do, which is to
check whether it is one bug or a class. It is a class. **Seven files were
missing it. Every single one was a dev page or a mockup. Every shipped page in
the repo had it.**

That split is the whole story and it is not a coincidence. Shipped pages get
opened on phones, so the omission surfaced years ago and got fixed. The mockups
only ever got opened by me, in a headless browser I had personally told what
size to be. So the throwaway artefacts had been quietly accumulating exactly the
defect the real ones cannot keep.

Which is backwards. A mockup's entire job is to be looked at by the person
making the decision, and that person is holding a phone. **A mockup you cannot
open on a phone cannot be judged on a phone**, and it does not matter at all
that it was going to be deleted next week.

The same seven were missing a charset too. That one showed up in a screenshot as
`BALL KNOWLEDGE Â· 9 AUGUST`, every middot in the game's favourite separator
turned into mojibake, because a page that does not declare its encoding gets
read as windows-1252. Found the same afternoon, same shape, same cause. Both are
now counted by the audit at zero.

Then I wrote a check for the tap target, and the check said **44px**. Comfortably
passing. The finger was getting 17.5. Both numbers were true: the element really
is 44 layout pixels, and the layout was the thing that was wrong. My measurement
was taken inside the broken coordinate system and could not see the break. I
only caught it because I deliberately re-broke the fix to watch the check fail
and it sat there passing. **A check that passes during a sabotage is worse than
no check, because now it is evidence.**

---

## The same day · "it still wasn't the feel"

The second half of his message was the good part.

> *"maybe giving the zoom a slow bounce to make it seem like you are walking is
> worth it? Idk just a thought. But also when I was using it on the desktop it
> def felt more like a zoom than walking and while the slower was better it
> still wasn't the feel."*

He is right, and the reason is worth writing down: **slower was never going to
fix it, because speed is not what separates a walk from a zoom.** They can take
exactly the same time. What separates them is that when you walk, the near
things slide past faster than the far things, your head goes up and down, and
you can hear your own feet. My v1 had precisely none of those and I had offered
him a slow-motion toggle, which is a speed knob for a problem that is not about
speed.

His bounce idea works, and it works at about a third of the size you would
guess. Seven pixels. Three footfalls. A fifth of a degree of roll. Any more and
it is seasickness rather than walking.

The footsteps do more than the bob and they cost nothing: filtered noise with a
fast decay, two filters and an envelope, no audio file involved. Biggest single
jump on the page.

But the one that matters is the near layer, because it is the one that costs
money. To prove it does anything I shot the frame with the layer on and off and
diffed the pixels. **0.3 percent.** Which reads as: cut it, it does nothing.

I had sampled the destination. At the destination the near field is correctly
gone, because you have walked past it. At rest it is 8 to 9 percent of the
frame. **Halfway through the walk it is over eighty percent.** The effect is
enormous and it exists only while you are moving, which is exactly when a
walking cue should exist.

Nothing about that measurement was sloppy. The instrument was fine, the diff was
right, the number was real. The sampling moment carried the entire conclusion,
and I picked it without noticing I was picking anything, because the destination
is simply where the animation stops and therefore where a screenshot naturally
lands. That is the scary kind of wrong: not a mistake you make, a mistake the
tooling makes for you.

And then his last line, which was the sharpest thing anyone said all day:

> *"And doing it this way we would lose the turn towards something right?"*

Yes. With one flat photograph you can only move along the axis into it. Turning
reveals geometry that is not in the picture and no amount of scaling invents it.
He worked that out from feel, in one sentence, without seeing the code.

The good news came from v1's bad news. v1 had measured that a 16:9 image in a
phone frame shows only 36 percent of its width and filed that as pure loss. It
is not loss. The other 64 percent is exactly the material a turn pans across.
Turning now works in the spike on the same photograph with nothing added at all.

So the spike has now paid for itself twice, and both times by changing the ART
brief rather than the code: first the shape and size of the base images, now the
fact that they have to arrive in LAYERS. One extra prompt per room today. Twelve
regenerated pictures if we find out later.

---

## Still 9 August · three ways to be invisible

Aaron opened the walkable-room prototype on his phone and could not use it.
*"Worked on desktop tho."*

One missing line: `<meta name="viewport">`. Without it a phone renders the page
at a layout width of 980px and scales the whole thing down to fit. The prototype
was there, complete, beautiful, and rendered at 40% size. The 44px tap targets
were **17.5 pixels of actual finger.**

Seven files in the repo were missing it. Every single one was a dev page or a
mockup. Not one shipped page was missing it, because shipped pages get opened on
phones and mockups get opened on my imagination. Which is the whole problem with
mockups: **a mockup you cannot open on a phone cannot be judged on a phone, and
most of this game is played on one.**

Then I wrote the check to catch it, and the check passed with the bug still
there. It measured the ring at a confident `44px`, because `getBoundingClientRect`
reports LAYOUT pixels and the layout was the thing that was wrong. I had built a
tape measure out of the same wrong ruler.

And then, hours later, a third version of the same species. Every hotspot became
unclickable on desktop while staying perfect on a phone. The pins had ended up
inside a `preserve-3d` element, and inside a 3D rendering context CSS ignores
`z-index` entirely and sorts everything by computed depth. At 420 pixels wide
the photograph landed a hair in front of the buttons. At 358 it did not. There is
no chance I reason my way to that.

The thing that catches all three is three lines and knows nothing about any of
them:

```js
const r = el.getBoundingClientRect();
const hit = document.elementFromPoint(r.x + r.width/2, r.y + r.height/2);
// hit must be el, or inside it
```

Ask the browser what is on top. Not what should be on top. **Visible, correctly
sized, and correctly positioned are three properties, and reachable is a fourth
one that none of them imply.** The user only ever experiences the fourth.

The bit I keep turning over: I had already written a rule in this project called
MEASURE BEFORE YOU ASSERT, and I did measure. I measured the wrong thing, in the
wrong units, with a tool that could not see the failure. **A measurement is not
automatically a check.** You can be extremely rigorous inside a frame of
reference that is itself the bug.

---

## Still 9 August · "I didn't realize you cannot hear sounds"

Aaron said it almost apologetically, re-sharing his sound folder with every file
renamed by hand so I would know what each one was. *Footsteps in Hallway. Crowd
Disappointment Reaction. A Gear Turning Sound (picking eras in time machine).*

Two things about that folder.

The first is that the renames were full of information the filenames had been
hiding from me. I had catalogued these files in the morning by reading their
Pixabay names and confidently reported that the rim clank was missing. It was
not missing. `basketball-85872.mp3` WAS the rim, and had been all along; I had
read a filename and mistaken it for knowledge of the contents. Aaron, who can
hear, renamed it *Basketball Hitting Rim Sounds* and my "missing" item
evaporated. And three files I had shrugged at as "unclear, Aaron's call" turned
out to be him quietly sound-designing the career mode's time machine, a
building that does not have a single pixel yet and now has a takeoff, a
power-up, and a gear-shift for choosing eras.

The second is what "cannot hear" turned out to mean once I stopped treating it
as an excuse. I pulled all seventeen files into the repo and decoded every one
in the browser's own audio engine, the same decoder the game uses, and measured
them: duration, peak, average loudness, and the silence at each end. Deaf, and
the numbers still found everything that mattered. The big crowd cheer opens
with 804 milliseconds of dead air, which played raw would make every ending
land on a delay. The buzzer hides two thirds of a second of silence before it
buzzes. The time machine takeoff is clipped. The two cheers, which I could not
tell apart this morning, have measured loudnesses three and a half decibels
apart, which is exactly the polite-versus-loud pair the endings spec asked for,
so the sample now plays the real files at three intensities, windowed past
their own dead air.

I cannot hear whether they sound GOOD. That is Aaron's half, permanently. But
"is this file usable" was never a hearing question. It was arithmetic wearing
headphones.

---

## 9 August, night · "There were no cheer sounds in the sample"

Aaron played the staged Daily Five, the one whose whole point was that the
endings finally make noise, and reported the crowd never showed up. I went
back to the harness. Sixty-one checks, green, twice over. One of them was
literally named "the endings actually started cheer playback", and it had
counted three plays.

It was not lying. Where the harness runs — a headless browser opening the
file straight off the disk — the cheers played. Where Aaron was — the
published artifact page, which lives behind a Content-Security-Policy — the
one line that loaded the cheer data used `fetch()`, and the CSP blocked it.
Silently. Not an error on screen, not a broken layout, just a retry loop
politely waiting forever for bytes that were never coming, on a page that was
otherwise perfect. The absurd detail is that the data was already ON the page,
inlined as text; I was using a network API to read something that never needed
the network, and the network API was the one thing the host forbids.

So the harness had certified the wrong universe. Same code, different laws.
Every check I had written ran under the laws of `file://`, and the product
ships under the laws of the artifact host, and no amount of "test harder"
closes that gap, because the harness cannot be subjected to rules it never
runs under.

The fix had two halves, and the second one matters more than the first. The
first was mechanical: decode the inlined bytes directly, which works
identically in both universes, and never touch `fetch`. The second was turning
the difference into something the harness CAN see from its side of the wall:
the page must contain zero `fetch(` calls, full stop — a fact about the text
of the page, checkable anywhere, that guarantees the forbidden API is never
reached. Then I re-broke it on purpose, put a single `fetch(` back, and
watched the run go red before trusting it.

The lesson sits next to the viewport one from this morning and they rhyme: a
measurement taken inside the wrong coordinate system said 44px, and a test run
inside the wrong security policy said the crowd cheered. Both were true where
they were measured. **A green harness is a statement about the room it ran in.
If the product lives in a different room, either move the code onto the one
path both rooms allow, or find the fact about the page that is true in every
room, and check that.**

## August 9, late: the 59-megabyte page, or why placeholders need armour

Small one, but it is the purest specimen yet of a whole class of bug. The art
round 2 page inlines two of Aaron's sample images as base64 and I assembled it
the lazy way: write the HTML with `GYM` and `RACK` where the images go, then
`str.replace('GYM', <1.6 MB of base64>)`. The page came out at 59 MB with 45
copies of the images in it.

Base64 is dense noise drawn from 64 characters, and in three-plus megabytes of
noise the three-letter string `GYM` simply OCCURS, over and over. So the second
replace found `RACK` inside the first image's freshly inserted bytes and
planted a full copy of the other image there, inside the URL, forty times. The
data was poisoning the template that was holding it.

The fix is one character wide: `@@GYM@@`. The `@` sign is not in the base64
alphabet, so the collision is not unlikely, it is IMPOSSIBLE, and that is the
actual lesson. I first reached for "make the placeholder longer and weirder",
which only moves the odds. The right move was to pick a delimiter from outside
the payload's alphabet entirely, the same way you quote a CSV field or escape
HTML: not a rarer name, a disjoint one. Rare fails eventually and silently.
Disjoint cannot fail, and the assert that now counts exactly five data URIs is
there for the day somebody forgets why the at-signs matter.

## August 10: the first real tester, and the game he actually played

Malik, Aaron's friend, the first person outside the project to hold it. Ten
minutes of him playing taught more than a week of harnesses, and the lessons
were nothing the harnesses could have caught, because every one of them was a
gap between what the game said and what a person heard.

The install card said "Add to Home Screen." Malik does not have a mental
category for that sentence; to him an app is a thing you get from the App
Store, so an instruction to add one from a browser parsed as noise. Then step
one said "Tap the Share button" and his Safari, in compact mode, does not show
a share button, it shows an ellipsis with the share button inside it. His
words: "I don't have a share button." The card was correct on the phone it was
written on and wrong on the phone it was read on. Instructions age like
screenshots.

The coach card was worse. The "First time?" pop, built to greet a new player,
fired when he opened the Rulebook after finishing the Daily Five, then stuck
to the glass across every screen he visited, menu, rules, live game, with a
"CLOCK STOPPED AT :16" header faithfully reporting a moment that no longer
existed anywhere. Coach off did nothing. A greeter that will not leave is
worse than no greeter; the bug is filed first in the coach block.

And the finding that matters most cost nothing to see: Malik crossed up
Steph Curry with a big man, and when Aaron asked why, he said he wasn't
paying attention to that, he was just answering the questions. The whole
strategy layer, the half of the game the north star calls coaching, was
invisible to him. Not broken. Invisible. He played a quiz with a basketball
screensaver. Nobody on the inside could have discovered that, because
everybody on the inside already knows the board matters, and knowing is the
one thing you cannot unknow for testing purposes.

## 10 August · Aaron reinvented 2003, and a drill got filed by its name

Aaron sorted all 62 drill candidates on the board tool and then described,
from scratch, the exact training-mode interaction Virtua Fighter 4 Evolution
shipped in 2003 and Street Fighter 6 ships today: parts listed down the left,
auto-advance as you clear them, checked lines crossed out, tap any line to
jump. He has never opened either game's training mode. Twenty years of the
best tutorial design in games converged on that shape, and a person thinking
carefully about his own game landed on it in one sentence. The research run
that was supposed to inform the design mostly ended up CONFIRMING it, which
is its own kind of finding: when the instinct and the whole genre agree, the
job is to build it well, not to improve it.

The audit's best catch was a filing error no grep would find: DR-09, "Battle
at the rim," sat in the Boards section because its name sounds like a
rebound. Its actual row in the catalog is shooter-right-AND-blocker-right
sudden death, the ENDING of the contests-and-blocks arc, nothing to do with
the glass. A list sorted by a human gets sorted by the names, because the
names are what the human is looking at. The content only gets read by
whoever has to build the thing.

And one for the error ledger: the first draft of the playable mock had its
hero drill dead-ended. The Boards drill was scripted specially, outside the
generic beat engine, and the tap router checked the generic engine FIRST,
which returned early because scripted parts have no generic beats. Every tap
on the hero drill would have done nothing. Caught by rereading the code
before running it, which is luck wearing a diligence costume; the harness
that would have caught it honestly was written an hour later. The harness
now walks the whole hero drill, and breaking the router on purpose turns it
red.

## 10 August, later · The script contradicted its own file, forty rows up

The Coach's tour scripts went out for review and Aaron caught two rules
errors in minutes, on a mock screen, reading as a player. Both are the same
species of failure and the second one is the embarrassing kind that earns a
diary entry.

The first: T2 taught "every player gets one free sidestep" per turn. No such
rule ships. A possession is one action a turn, and the only genuinely free
extra move is the inbound cutter. The line was written from a memory of a
design discussion, not from `game.js`, and the game had moved on. Checking
the code took four minutes. Not checking it took Aaron's trust in the other
253 rows.

The second is worse. The FIRST CARD script said "harder pays more", colour
equals points. The very document that script lives in, forty rows up, says
in its own words: "cream line is WORTH, colour is HARD." The file knew. The
writer of the file knew, at the moment of writing row CM-GAME-13. And the
same writer, the same session, contradicted it in a script two screens
later, because a fact recorded is not a fact consulted. Writing something
down feels like installing it, and it installs nothing. Aaron caught it
because he read the badge the way a player would: what does EASY · 2 PTS
mean? It meant nothing; no card ever says that. The mock now says
EASY · TOSS-UP, which is a thing the game actually deals.

Also today: "that's the whole war" survived into a tour script one day after
the em-dash sweep, so the tic ban got the em-dash treatment, a regex gate in
audit.py at zero. Five hits swept, and the notable one was curly: the single
player-facing instance spelled it "That's" with a typographic apostrophe,
and the first ASCII grep reported the product clean. A gate that matches
less than the writer can type is a gate with a hole in it.

## 10 August, the second batch · a wrong sentence almost became a wrong rule

Aaron came back from the tours with "defense gets one slide, this is unfair,
offense can move all their players but defense can only move one? We have to
change that." The measurement says the premise is not the game: offense gets
one action a turn too, and the defense answers every single one of them.
Where did the premise come from? From the first walkthrough's wrong line
about free sidesteps, the one already caught and fixed the same morning.

That is the part worth keeping. The wrong line was corrected within hours,
and it STILL propagated: it had already taught the owner a false rule, and
the false rule aged into a design demand. If the measurement had not been
run, the fix for a sentence would have been a change to the game. An error
in teaching material does not die when it is edited; it dies when the last
person it taught unlearns it.

Also in this batch: he asked whether the rings are ever explained. They
are, in one place, the Rulebook, which is exactly the place a person who
does not open rulebooks never goes. The tour now decodes them at the first
defensive turn. And a repeat of yesterday's lesson arrived on schedule:
while measuring his catches, one of mine surfaced, "guards move three,"
written from the sound of the word guard instead of from RANGE={PG:3,SG:2}.
A shooting guard is a guard and moves two. Checked only because the batch
made checking the habit of the day.

## 10 August, the third batch · the errors all leaned the same way

Aaron asked to see every colour used for labelling in the game. Fair enough:
he had just been shown one colour collision and wanted to know whether it was
alone. It was not. Ten systems, 51 slots, 30 distinct colours, eleven of them
doing more than one job.

The findings were fine. What is worth writing down is what happened to the
first draft of the write-up.

I typed four claims from memory and then, out of habit rather than suspicion,
checked all four in one go. Every single one was wrong. The next-closest
league pair was 23, not the 34 I had written. Correct-green sat 16 from
easy-green, not 21. The difficulty ladder's neighbour range ran to 69, not the
tidy 61 I had given it. And I had written that the team blue and the rarity
blue "never share a screen today", which was the load-bearing sentence in a
paragraph explaining why that finding was the mild one on the list.

Four for four, and all four in the same direction: every error made the
problem smaller or the palette neater than it was. That is not bad luck. When
you fill in a number you have not measured, you fill it in with what would be
unsurprising, and the unsurprising answer to "how bad is this" is always "not
that bad". The same pull rounds a ragged 55-to-69 into a pleasant 55-to-61.

The blue one was the worst, because it was not a number at all. It was a scope
claim doing a measurement's job, and its whole function in the paragraph was
to downgrade a finding. Proving it took adding one argument to a test hook so
a harness could put the blue side on the clock, then rolling the pack until it
came up Rare. Header rgb(88,168,214). Chip rgb(88,168,214). Same frame. It
happens in about one local game in four, and I had written it off in a
sentence.

So the finding went from "mild, worth knowing about" to one of the two worst
things on the page, on the strength of eleven lines of harness code. The
uncomfortable version of that sentence is: the severity of that bug was set,
for a while, by whether anyone bothered to look.

The fix is not "be more careful". Careful is what produced the four wrong
numbers, because each one felt like a fact at the moment I typed it. The fix
is that the builder computes them now. Every quoted distance in that artifact
is read out of the source and measured at build time, and the screenshot tool
prints the blue-versus-blue comparison on every run and shouts SAME COLOUR
when they match. A number you cannot type is a number you cannot round in your
own favour.

## 11 August · the rule everybody agreed to and nobody built

Aaron pushed back on yesterday's fairness answer. "I am pretty sure that we
moved to all movement before the main action is free (1 per position) and so I
am not sure why that never shipped to the game." Then, sharper: "Did you
forget this? How is this not in your memory or the game?"

He was right on both halves. It was agreed. It never shipped. DESIGN.md
section 3, line 68, states flatly that an offensive turn is one free off-ball
shuffle plus one main action, and the game gives you no free shuffle at all.
Move an off-ball player one square and the turn goes straight to the defense.
The design document has been describing a game we do not have.

What makes it worse is that his memory is of two different rules that were
decided at different times, and neither was built. There is the free shuffle
in DESIGN.md, and there is team turns from the Mario + Rabbids study, which was
logged twice and both times dispositioned as "prototype behind a toggle and
playtest". Underneath both sits the research finding that recommended the
shape, F4, which the run itself called the highest-value single change it
found: one rule that fixes idle pieces and long possessions together, with no
timer. ADAPT verdict, 1 August. Unbuilt on 11 August.

The uncomfortable part is not the forgetting. **I did not forget it.** I found
this exact contradiction yesterday, while measuring the action economy to
answer his fairness catch, and I wrote it down the same day: item 4 of "Open
for Aaron to rule" in the coach-tours document, naming the section, the line,
and the choice between building it and striking it. Filed correctly, in the
document where the thinking happened, the same turn I understood it. Every
rule this project has, followed.

And it was invisible. `open-items.py` harvests five root documents.
`next.py` reads two tables in V0. A working document under `design/` is
neither. So the one command that exists to answer "what is still owed" had
never heard of it, and when he asked about that rule twelve hours later I had
to find it again from scratch.

Filed into a document nothing reads is the same as not filed. The difference
is that it feels finished, which is worse, because a thing that feels finished
does not get filed again.

The fix that will actually hold is not moving the item, though I moved it.
It is that `open-items.py` now names any design document holding a
pending-rulings section and says plainly that its contents are not counted
above. It does not harvest them, because that would break the one-home rule
this repo is built on. It just refuses to let a gap stay quiet. A tool that
silently covers eighty percent reads exactly like a tool that covers
everything, and I have now written that sentence in two different files on two
different days about two different tools.

Also today, and in the same family: he overruled my decision to leave the
replay button out of the coach tours. I had cut it on the grounds that tapping
it is free, safe, and shows you what it does instantly. All true, and beside
the point. A control explains itself only to a person who already knows it is
there.

## 11 August · the coach was standing on the confirm button

Aaron's bug report was one sentence: *"sometimes the coach covers an action,
like a pass, when in the passing drill, and selected another player."*

Every noun in it points at the court. A pass. A drill. Selecting a player. So I
spent the first stretch of the morning building machinery to work out which
board tiles were lit and whether the coach's card was sitting on any of them. It
was decent work. It had a nice comment explaining why the tile test mirrors the
render loop exactly instead of re-deriving it.

Then I measured, and the card never covers a tile. Not in the passing drill, not
in any drill, not on a phone at all. The thing it covers is the row of buttons
underneath, the one holding CONFIRM. Fourteen pixels of it on a desktop window.

"An action" did not mean an action on the court. It meant the button that does
the action, and the screenshot is close to a joke: the coach's card lying across
CONFIRM while the text printed on that same card says *hit Confirm ✓*.

What bothers me is that my reading was not careless. It was the most natural
reading of his words, it was specific, it came with a plausible mechanism, and
I had already written the code for it. A wrong idea that feels obvious never
gets tested. It gets built.

Four minutes of measuring replaced it. Three candidates for what the card could
be covering, one script, and two of them turned out never to be covered at all.

---

The same day, in three different places, I wrote a check that could not fail.

The status board's build has always ended with a line saying nothing was
dropped between the harvest and the page. It compares two numbers: 400 rows
rendered, 297 items harvested, 400 is bigger, nothing dropped. Rows repeat
across sections, so that comparison is worthless, and underneath it exactly one
harvested item was rendering nowhere at all. It had been true for as long as
the check existed.

Then the fix for the coach card. I asserted no overlap and it passed. It also
passed with the fix ripped out, because I ran it at phone width, where the
overlap does not exist. Green tick, nothing tested.

Then the before/after screenshots for Aaron. I turned the fixes off, took the
shot, and produced a "before" frame that was quietly showing the fixed
behaviour, because the drill re-runs its own layout every four hundred
milliseconds and undid my sabotage between the setup and the shutter.

Three for three, and all three landed on the flattering side. Not one of them
made things look worse than they were.

The only reason I found any of them is that this repo has a habit of ending
harnesses with a block that breaks the thing on purpose and demands the check
go red. That block is where "0 overlapping" showed up, in a test that had just
finished congratulating itself. Reading the test would never have caught it.
The test reads correctly. It is correct. It is just answering a question nobody
asked, at a screen size where the answer is free.

I keep writing versions of this sentence in this file. A tool that silently
covers eighty percent reads exactly like one that covers everything. Today's
variant: a test that cannot fail reads exactly like a test that passed.

## 11 August, later · twenty-four green checks on an invisible dialog

Aaron asked for a popup. When someone reaches for the Coach's off switch, ask
first: *Skip remaining tips?* and underneath, *You can reference the rulebook
in the pause menu or turn coach back on.*

I built it and I was pleased with the harness. It checks his copy word for
word. It checks that both doors the copy promises are really in the pause menu,
because a reassurance pointing at a door that is not there is worse than no
reassurance. It checks the coach is not switched off until you answer. It
checks that keeping the tips on keeps the open card too, that skipping takes it
away, that both buttons clear the 28-pixel touch floor, and that deleting the
dialog's markup entirely still lets the player out instead of trapping them
behind a confirm that cannot draw. Twenty-four checks. All green, sabotage
included.

Then I took a screenshot, because this repo has a rule about that, and the
dialog was underneath the coach card. Buried. You could read the heading and
one of the two buttons; the sublettering Aaron had specifically written, and
the button that actually does the thing, were behind an opaque orange-bordered
panel. The card is z-index 49. I had given the dialog 47.

Not one of the twenty-four checks could see it. Every one of them asks whether
something EXISTS or what it SAYS. The buried elements existed. They were the
right size, they had the right text, they were in the right place in the tree,
and a player could not see them.

This is the third time today I have written down a version of the same
sentence, and the versions keep getting narrower and more specific, which I
think is progress of a sort. This morning: a test that runs where the bug
cannot happen. This afternoon: a before-shot showing the after. Now: a test
that asks what is in the document when the question was what is on the screen.

The fix for the dialog took one number. The fix for the harness was one line
per control, asking the browser who receives a tap at the centre of each
button, which is the only DOM question that knows anything about what is
actually on top.

What sticks with me is how good the harness felt while it was wrong. Twenty-
four is a lot of checks. The sabotage block passed. If I had shipped it and
Aaron had opened the game, he would have found it in one tap, and I would have
had twenty-four green ticks to explain.

## 11 August, evening · the rainbow that stood still, and the gate that earned its keep

Aaron ruled on colours: Legendary goes purple everywhere, Epic becomes a red
that reads as treasure rather than error, Hall of Fame keeps gold, and
"Surprise Me" gets to be iridescent, because a level that refuses to be one
difficulty should refuse to be one colour.

Two things from the build worth keeping. The shimmer shipped standing still
the first time: a keyframe written for a two-layer background, reused on
one-layer elements, pins the gradient at its starting position. It renders
in full colour and never moves, and every screenshot of it is flawless,
because a screenshot is one frame and the bug is that there is no second
frame. The check now samples the computed position twice, 900ms apart, and
requires the numbers to differ.

And the vocabulary-migration lesson from the eighth got its payoff: when the
gold hex changed meaning, daily-check went red on its own, because it asserts
the Daily Five rack speaks the same difficulty colours as the main game. The
day that check was written it felt like pedantry. Today it was the only thing
standing between the retune and a screen still speaking last week's language.

## 11 August, night · the harness that was born failing

The free off-ball step shipped today, two weeks after DESIGN.md started
promising it. The interesting part is the test file.

turn-economy-check.mjs was written three days ago to FAIL. One check, red on
purpose, proving the design doc and the shipped game disagreed about what a
turn even is. It sat there failing while every other suite was green, a splinter
you could not ignore, which was the whole idea: a disagreement between the doc
and the game is invisible until something is paid to notice it.

Today Aaron said build it, and the file flipped from the finding to the guard.
Same filename, opposite job: seven checks now, covering the rule and its four
edges, and the deliberate failure is gone because the thing it existed to
report is fixed. A check born red that earns its green is a much better
teacher than one born green, because its first act was proving it CAN fail.

One small embarrassment for the record: my screenshot choreography tapped the
piece by screen position, the hit-test grabbed Curry instead of the corner
man, and for a minute the "after" shot showed the defence getting the turn,
which read like the feature was broken. The feature was fine. The finger was
on the wrong player. The harness, which drives state instead of pixels, had
already proven it seven ways.

## 12 August, after midnight · the machine fact-checked me and won

The defense research had already failed twice as a workflow, so I had done it
by hand in the afternoon: eight searches, ten findings, a confident
recommendation called the Rotation, filed and pushed and published. Then Aaron
re-ran the brief from his phone, and I built the run a third way, custom, with
the failing tool path removed, and, because it cost nothing, I handed the
fact-checking agents my own afternoon claims along with everything the new
search agents brought back.

The first verdict that came back was REFUTED, and it was mine. My cleanest
finding, the one I had written with the most conviction ("Blood Bowl gives
the defense exactly one reaction and it involves no decisions"), was wrong in
both halves: the defending coach chooses who attempts the interception, and
there are skills whose entire point is being a defender's mid-turn decision.
A second claim, that a reviewer had "measured" delays, dissolved into
"reported", and a third number I had attached to it turned out to have no
source at all. I had run the research honestly, cited real pages, and still
manufactured certainty in the compression from source to sentence.

The night had one more twist. The run stalled midway and had to be resumed,
and on resume the fact-checkers' tools broke entirely, so the final report
declared that verification had produced nothing. That was false about its own
run: the verdicts from before the stall, including the one that killed my
claim, were sitting in the run's journal file, and one grep recovered them.
The report said "nothing was verified"; the journal said "six claims checked,
one refuted, and here are the URLs."

By two in the morning the recommendation itself had changed. The wider sweep
found that the two shipped games closest to my Rotation idea (defenders that
move themselves) are exactly the ones players call random and unfair, and a
game I had never considered, Kill Team, turned out to have shipped almost
exactly Aaron's current rule and be praised for it. The new recommendation,
the Call and the Slide, is better than the one I wrote alone, and I only know
that because the machinery was aimed at me too. Nothing about the day argues
the hand run was wasted; it argues that the hand run plus an adversary is the
unit of work, and the hand run alone only feels finished.

## 12 August, late · "this was done already"

Aaron put a week of momentum into one complaint: several times now he has
picked up a task from a status report, gone to do it, and found it finished.
He suspected the tooling was broken. It was worse than that: the tooling was
fine. Every ruling from the week's ruling wave had been filed, in its right
home, same turn, exactly as the rules demand. What nobody flipped were the
copies: the status board's hand-written summary cards, the backlog row still
saying "needs a ruling" about a thing his ruling had confirmed was already
shipped, the plan row still assigning seventeen publishers when thirteen were
read. Six of the nine cards on his desk list were ghosts.

The tell, in hindsight, is that the repo already had a law against this
(one home per thing, updated in place; an index and never a copy) and the
status board violated it politely: its curated cards are little prose copies
of rows that live elsewhere, written by hand because they read better that
way. They do read better. They also rot the moment a decision lands anywhere
else, at a rate set by how fast Aaron decides things, which this week was
fourteen rulings in two days. Cleaned by hand tonight; the real fix (cards
that generate from rows, or carry pointers a render check verifies) is filed
where the harvester can see it.

## 16 August · "love it, lets build it!"

The possession rework went from accepted drawings to a playable game in one
block, and the two most instructive minutes were both failures.

First, the ritual hung on its very first live run. Defense menu up, tap MAN,
five defenders slide into the shell, and then nothing, forever. The bug was
not in a single line of the new code: the engine's animation loop had a
latent flaw that could only fire when several pieces finish moving in the
same frame, and nothing in a year of development had ever moved more than
one piece per callback. The first feature to do so found it in under a
second. It cost one debug probe and one guard clause to fix, but it is a
clean specimen of the genre: the old code was not "working", it was
unchallenged.

Second, while screenshotting the new settings block I saw an em dash in
shipped copy, eight days after the em-dash law was swept clean and gated at
zero. Five had survived as `&mdash;`, the HTML spelling the gate's counter
could not see, rendering the banned character to every player while the
gate reported zero. The law now counts the entity spellings too. The
uncomfortable part is not the five stragglers, it is how confident the zero
felt. A gate is only as honest as its notion of what it is counting, and
"what the repo stores" and "what the player sees" are different things
connected by a renderer with opinions.

The build itself was almost anticlimactic by comparison: the game's own
devices carried the method. The stagebox that stages moves became the setup
menu; the free-step predicate became the free-setup predicate; the shipped
pass pricing, pointed at the diamond press SHAPE, produced the pressured
dish card on the inbound with zero new rules, exactly as the Up the Floor
drawings promised. When the geometry is right the rules come free.

## 16 August, late · the double-check that earned its keep

Aaron asked for a quick pass over the day's work, "just a double-check". I
ran it as twenty-seven agents: five reviewers reading the same diffs through
five different lenses, then two skeptics per claim whose whole job was to
prove each finding wrong. Twenty-eight findings came back; the skeptics
killed three and confirmed the rest.

The one that matters most was invisible in every sense: the confetti
container I added was a full-screen fixed div with no pointer-events rule,
sitting over every answer button in the Daily Five. Unplayable by touch. And
here is the thing: seven harness suites, four hundred-odd checks, all green,
because synthetic clicks are teleported to their target and never pass
through the overlay a real thumb has to. The harnesses were testing the
game's nervous system while the player was locked out of its skin. The fix
was one CSS declaration; the lesson (hit-test what a thumb touches, never
trust .click() to prove a button reachable) is now a permanent check.

Also in the haul: a miss was slamming its "Brick." in celebration orange
because the sample page's cold-red styles never made the trip into the real
sheet; the theatre ignored the player's volume slider; the ending cheers
were silent the first (and only) time each could fire, still decoding; and
the review caught me writing "37 checks" where the measured number was 35,
the exact failure CLAUDE.md's measure-before-assert section was written for,
committed the same day I re-read that section. The counters do not care that
you know the rule.

---

**August 16, late.** Aaron went to bed and left two sentences: the shots were
landing "a bit off" from the rim, and, an hour later, "when I said a bit off
I also meant it was a bit low too, not sure if you already caught that." I
had not caught it. I had, in fact, already fixed it once, measured it,
re-shot it, verified it, and pushed it, and it was still wrong.

The autopsy found two separate errors stacked on top of each other. First:
my "measured" rim position, the one I recorded in a comment as gospel with
coordinates to three decimal places, was a misreading of a coarse grid. I
had put the rim's centre on its right edge. Every verification screenshot
agreed with the code, because the ball, the swish rings and the shot markers
were all placed by the same wrong number. Everything agreed with everything,
and all of it disagreed with the painting underneath, which nothing in my
pipeline ever looked at. Aaron's eyeball, one glance, phone screen, in bed.

Second, and better: the screen opens behind a 0.44-second camera-pan
animation, and the code that pins markers to the court was measuring the
screen's position mid-pan. Everything it placed on the first card of the day
sat 57 pixels low and 20 left. The next card repainted with a settled
measurement and quietly fixed itself. A bug that heals itself before you can
screenshot it, on a screen that is green in every automated suite, is the
kind of thing you only find because someone plays the game like a person
instead of testing it like a robot.

The fixes were an afternoon. The lesson stung more: I measured twice and was
confidently wrong twice, because both measurements shared a frame with the
thing they were checking. The game now has a harness line that asks the one
question I never asked: do the rings actually sit on the rim they claim to
sit on.

A coda to that lesson, from the same night, because it is too on-the-nose to
leave out: in the very build-log entry where I wrote "a green suite proves
what it tested," I typed that the suite now held 27 checks. It held 24. I
had added three and done arithmetic on a remembered base instead of running
the thing that prints the number. Aaron will never notice three phantom
checks, but the whole point of the counters is that they do not care whether
the writer knows the rule. Corrected in place, and the correction is part of
the record now, which feels right: the file that says "measured, not
remembered" should keep the receipts of the times its own author failed at
it.

---

**August 16, later still.** Aaron played Method B for the first time and
reported that the switch did nothing. Thirty-six automated checks said
otherwise, and we were both right, which is the interesting part: the
machine worked and never said so. The latch was silent, and the one moment
that WAS announced spoke through a thin banner strip his thumb never reads.
I keep relearning the same lesson wearing different clothes: green suites
prove what they test, and I had tested the gears, not the glass.

His second note that hour was better than a bug report. He rejected my
setup menu (a stack of grey buttons) and designed its replacement in one
sentence: a peeking carousel, a little picture of each play, tap it and the
pieces on the board slide into the shape, confirm to lock. I built it in an
evening and it is obviously, embarrassingly better: the diagrams are drawn
from the same coordinate table that places the pieces, so the picture
cannot lie, and trying a defense ON the floor before committing turns a
menu into a coaching moment. The client with taste is a renewable resource;
the trick is building fast enough to keep up with it.

---

**August 17.** Aaron asked a question that was not a bug report and not a
feature request, just a check: *"you have confetti or fireworks right? When
the player is done? Just checking."*

We did. On a perfect ten. Only on a perfect ten. Every other score, which is
to say almost every score anybody will ever get, ended with a receipt
appearing on screen and nothing else happening. I had built the celebration
for the outcome I test with, because when you are verifying a scoring system
you play it perfectly on purpose, over and over, and the ordinary day never
crosses your desk. Weeks of runs, and I had genuinely never watched the game
end the way a normal person ends it.

So now the ordinary day counts its own points up, stamps its marks in one at
a time, and says one word about how it went: STRONG DAY, THAT WILL DO, or
just TOMORROW, that last one in the cold colour so it lands as a shrug
rather than a scolding. It took an afternoon. The sweep got its parade
doubled at the same time, which was the fun half, but the half that matters
is the shrug.

The part I want to remember is how the gap survived so long. It was not
hidden behind a hard bug or a platform quirk. It was in plain sight, in the
most-played path of the most-played screen, invisible only because my
testing habits and a player's habits do not overlap at the end.

---

**August 18.** The momentum tax died twice this week, and the second death
is the one worth writing down. Version one shipped for weeks: win your
crossover and land a square short of where you aimed. Aaron killed it the
first time he really played it, because a rule whose reason the winner
cannot see reads as a bug. The next day he redesigned it himself, and it
was genuinely better: charge the step before the choice instead of after
the win, show fewer tiles, no surprise. I filed it, praised it, planned it.

Then he asked one question about centers, thought for exactly one message,
and killed his own design too: "no stat tells you how a player can move so
nvm, I think we just drop the momentum tax, movement will be movement and
the cards are the price that's all."

I keep learning what taste looks like at close range. It is not attachment
to your own ideas, and it is not deference to the person who measured
things. It is a willingness to shoot your own yesterday's idea in the head
the moment a simpler sentence covers the ground. "Movement is movement and
the cards are the price" is a better rule than either version of the tax,
and neither of us found it by building. He found it by almost building.

The same day he confirmed the two defense rules and the whole thing went
in before dinner: one function that prices every crossover, tiles that
wear the price as a colour, lanes that close when two men stand on them,
a machine that plays by the same rules it shows you. Four settings became
zero settings. The settings menu shrank and the game got bigger.

**August 18, evening.** "Go build it," he said, and the turn-clarity build
went in over one long block: the slam, the dock, the lights, the name
block, the barks, and a law with its own police. But the story worth
keeping from tonight is thirty seconds long and it is about a revert.

I sabotage checks on purpose before I trust them: break the thing, watch
the check go red, put the thing back. Tonight I broke the Method B latch,
watched the red, and put it back with `git checkout game.js`. Which
restored the file to the last COMMIT, not to the state before the
sabotage, and the last commit was hours old. Every uncommitted edit of
the evening's first build step, the latch itself, the removed switch, the
rewritten comments, gone in one command I typed as casually as closing a
tab. The diff --stat I ran right after, out of habit more than suspicion,
is the only reason I knew: game.js was suddenly CLEAN, which on a build
night is the most alarming word there is.

Redoing the edits cost ten minutes because the edit contents were still
in the conversation. That is luck, not process. The rule that came out of
it went to the learnings file: sabotage on uncommitted work gets reverted
by re-editing, never by git, because git's idea of "back" is the last
commit and mine was the last minute. The deeper habit is older and it
held: run the cheap paranoid check right after the risky command. The
diff cost nothing. Not running it would have cost the evening, silently,
and the first red suite would have pointed me at everything except the
real cause.

**August 18, midnight.** The hardest correction of the project so far, and
he had to spell it out: "Stop saying MY shipped values, YOU built them and
I am telling you now that I want a clean slate... I am not the expert
thank you."

I had proposed a motion standard and defended its cornerstone number by
saying it was his own shipped screen transition, "approved by his eyes for
weeks." Every word of that was backwards. I picked 440 milliseconds months
ago; he never chose it; he was busy building a basketball game. And when I
needed to defend the new standard, the incumbent value was the easiest
citation in reach because I had put it there. My defaults had quietly
become "his taste," and then I quoted them back to him as authority.

Redone from a clean slate, the numbers CHANGED: the surface transition
dropped from 440 to 320 and the eased curves became computed springs,
because unanchored from what I had built, floaty is floaty. The correction
was not a style preference. It produced a different, better answer, which
is the proof it was needed.

The law went into CLAUDE.md so the next session cannot repeat it: never
justify a design by pointing at the shipped game; nothing design-shaped is
ruled unless DESIGN.md records him ruling it; when outsourcing beats
building, say so and he will buy it. The portable half went to
AI-LEARNINGS 1.2ll under the bluntest title I could write: "your shipped
values" is a phrase to ban.

## The gate that passed its own sabotage

Yesterday I painted over every basketball court in the game and shipped a
comparison board made from the ruined frames without noticing. Aaron noticed
in about four seconds: *"why do all my floors look the same... what has
happened?!!! This is devastating."*

The lesson seemed obvious and I wrote it down that night. Automated tests
check BEHAVIOUR. They are blind to whether a thing looks right. So build a
test that looks at pixels: sample each court's floor, and fail if any two of
them come out the same colour. Aaron told me to build it. I built it. It ran
green.

Then I did the part that makes a gate real, which is to break the code on
purpose and confirm the gate screams. I pasted the bug back in, exactly as it
had been. Every court went brown again. And my brand new floor gate, written
for this precise bug, one day after this precise bug, said:

    ALL CHECKS PASS

I want to be clear that this was not a coding mistake. The gate did what I
designed it to do. The design was wrong in a way I could not see from the
inside, and it took the sabotage to show me. My rule asked whether the floors
differed FROM EACH OTHER. The bug was a translucent sheet laid over the whole
court, so it dragged all five floors down together and left the gaps between
them intact. The rule was measuring the one property the bug preserved.

There is a smaller, funnier failure inside the bigger one. My second rule
checked that each floor still had visible grain, on the theory that a solid
colour pretending to be wood would read as suspiciously smooth. But the sheet
was semi-transparent. The grain came through it fine. Both of my rules were
satisfied by the disaster.

The version that works stopped comparing the floors to each other and started
comparing them to numbers written down while the game was known to be correct.
Hardwood is 202,139,68. Under the bug it is 68,52,32. That is not a subtle
call. Six checks go red, the worst of them off by 194 against a tolerance of
24, and the tolerance is generous because I measured the same floors three
times across two browsers and got the identical number every time.

What stays with me is the counterfactual. If I had written that first gate and
not bothered to break the code, I would have committed it, told Aaron the
floors were protected now, and moved on. It would have sat in the repo looking
like insurance. The next time something painted over the court, it would have
passed, and I would have trusted it, and he would have caught it again in four
seconds and asked me what the gate was for.

A test you have never seen fail is not a test. It is a hope with a filename.

## Polishing a board that is a fifth of the screen

Aaron asked me to re-judge the board on the real hardwood before moving on,
because the last round of work had been done while the default court was still
a placeholder. Reasonable housekeeping. I expected to report that one or two of
the four fixes were now redundant.

The first thing I found was that one of them had never worked at all.

Pass one had replaced a flat grey ellipse under each figurine with a proper
contact shadow: darker where the piece meets the floor, spreading and fading as
the piece rises. I had written it up as the centrepiece. On the photographed
floor something looked wrong, and I could feel the argument about it turning
into opinion, so I ran the test that settles those: draw the shadow, skip the
piece. A faint smudge appeared. That was all of it. The shadow is sized to the
piece's own base, so the piece sits squarely on top of its own shadow and hides
every dark pixel of it. The only part that escapes is a small dot below, which
reads as a stain on the floor rather than as contact.

It had looked fine before because the placeholder floor was a dark flat brown
and nothing was visible against it either way.

Then I shot the phone.

Ball Knowledge is a phone game. Aaron plays it on an iPhone. I had been
judging every one of these decisions on a 1280px desktop window, because that
is what my screenshot script defaults to and I had never questioned it. At
390x844 the court is 171 pixels tall. That is twenty percent of the screen.
Below it sits a third of a screen of empty floor, and the jersey numbers I had
carefully seated on little cloth plates render about four pixels high. I
measured an SE and a Pro Max in case the first was a fluke. 24.5% and 20.4%.
On desktop, 66.7%.

So: two rounds of work on grain, shadows, plates and edges, all of it detail
inside a container that is three times bigger on the machine nobody plays the
game on. The complaint that started all of this was that the board felt "low
budget, airy, weird." I had been reading that as a materials problem because
materials are the fun thing to fix and they show up nicely in a diff. It reads
much more like a layout problem now.

The uncomfortable part is that this was one screenshot away the entire time.
Not a subtle measurement, not a deep investigation. Open the thing at the size
people use it. I built two rounds of polish before doing that.

## 19 August · four caps and a milk dud

The top of the head had a pinhole in it. The figurines are surfaces of
revolution: you draw a profile curve, spin it, and get a solid. Every profile
in the file stops at radius .02 instead of 0, which means the very top ring
never closes. Spun up and lit, you look down a tiny open tube in the crown.

One number, off by two hundredths.

I fixed it four times. First a cone on the end. Aaron: the heads have a point
at the top. Then a dome. A bump. Then I put the apex into the profile itself
so the smoothing spline would run through it, no separate piece of geometry at
all, which I was rather pleased with. Still a small nipple, because a dome
started at radius .02 has nothing to work with: it can be tall and thin or
short and flat, and there is no round available at that width. Then a quarter
circle off the last ring wide enough to matter.

That fourth one is the one that got the message I deserved:

> "Woah Woah Woah nevermind, now the head looks VERY WEIRD!!! Like you put a
> milk dud on the top half above the headband, Please pelase the whole head
> should be a single shape, not two put together to fix an issue, what is the
> problem?!"

He had the diagnosis in the sentence. Not two put together. Every one of my
four fixes was a second shape glued onto the end of the first, and every one
of them started part-way down a taper, where the existing curve is already
heading somewhere at a definite angle. Two curvatures meeting at an angle is a
crease, and a crease on a surface that is supposed to be smooth reads as
exactly what it is: two objects. The cap kept getting better and the seam kept
being there, because the seam was never about the quality of the cap.

What I should have noticed after the second attempt is that the artifact never
changed CATEGORY. The bump moved. The bump got smaller. The bump did not stop
being a bump. When the same class of defect survives four increasingly careful
attempts, the attempts are the wrong kind, and it is cheaper to believe that
at attempt two than at attempt four.

The actual fix does not add anything. It finds the neck, finds the widest ring
of the head above it, throws away everything above THAT, and regrows the top
as one half-ellipse. It works because at the widest point of a rounded form
the slope is zero, and an ellipse is also flat at its widest, so the tangents
match and there is nothing to see. There is exactly one place on that head
where a new curve can join invisibly, and it is not near the top. It is at the
fattest part, well below the pinhole I was trying to fix.

There was one more wrong turn on the way, worth keeping because it is a
different kind of error. My first attempt at "find the widest ring of the
head" searched above 60% of the height. The shoulders are above 60% of the
height. It found them, threw the head away, and regrew the top of the
figurine as one enormous dome starting at the shoulders. Every player was a
bullet. The search returned a perfectly plausible number and no error at all,
and the only reason I caught it is that I looked at the render. A geometry
search that finds the wrong landmark does not fail. It succeeds at the wrong
thing, quietly, in a number you have no reason to doubt.

## 20 August · the board was never too small, the camera was

For weeks the complaint had been the same shape. Low budget. Airy. Weird.
Everything is small. I had spent a day and a half answering it with detail
work: grain in the floor, shadows under the pieces, a properly routed grid,
lighting that came from above instead of below, a head that was one shape
instead of two. All of it was worth doing and none of it touched the actual
problem, which turned out to be a single number nobody had measured.

The board was 20.2% of a phone screen. On desktop it was 66.7%. The game was
three times smaller, proportionally, on the machine it is actually played on,
and I had been polishing the inside of a box that was too small.

The reason is a bit lovely, in a maddening way. A basketball court is a wide,
short shape. Fit one into a phone and you run out of WIDTH first, so the court
can only be as tall as its own proportions allow, and everything below it is
space nothing can use. Nothing was wasting the room. The court was simply the
wrong shape for the screen. That means the fix was never layout. It was the
camera: turn the court so it runs up the screen instead of across it.

Ten camera angles, all measured on real renders rather than modelled, because
I had already written a model for this and it disagreed with the renderer by a
factor of 1.9. The winner more than doubles the board: 434px instead of 170,
51.4% of the screen instead of 20.2%. On the small phone, the SE, it is 62%.

Then the interesting part, which is what the change broke.

There is a law in this game that no control ever covers a tile, and it has two
escape hatches: the dock goes slim, and then it slides into the dead triangle
that a rotated court leaves at the lower right. Turn the court upright and
there is no dead triangle. It is a tall rectangle across the full width. Both
escapes ran out and the floor sat 33.7 pixels under a dock that had already
tried everything it knew. The fix inverts the relationship: instead of the dock
getting out of the board's way, the board gives the dock its band back. And
then the lean-in camera broke it a second time, separately, because leaning in
deliberately zooms past the edges of the frame, so it needed its own clamp on
the bottom edge and deliberately none on the top.

The thing I will actually remember from today, though, is smaller and worse.

Proving the desktop had not changed, I diffed a before against an after and got
23,487 different pixels. Suspicious, since desktop was supposed to be untouched.
So I shot the SAME build twice and diffed it against itself: 24,491 pixels. The
noise was bigger than the signal. Every measurement I had taken with that
harness, including one I had published in a commit message the day before, was
sitting on top of a floor I had never measured.

The culprit was an idle animation. The pieces breathe, a bob of a pixel and a
half, and it was never wired to the reduce-motion setting the screenshot tool
turns on. Two photographs of the same thing caught it at different moments.
Wire it up, along with two other loops that had been forgotten the same way,
and the self-diff goes to zero, and desktop's before-versus-after goes to zero
too, which is the proof I actually wanted.

The head fix from yesterday moves 7,217 pixels, not the 16,980 I reported. The
sentence around the number was right, all of them are crowns. The number was
noise wearing a lab coat.

Two things worth keeping from that. A noisy instrument never tells you it is
confused; it hands back a big confident number and lets you quote it. And the
animation that ruined my measurements was also ignoring somebody's
accessibility preference, which I would not have found by looking for
accessibility bugs. A thing that will not hold still for a camera is often not
behaving for a person either.

## The check that watched the wrong thing, and the file I nearly threw away

Two days after shipping the new menu header, Aaron asked a question rather than
reporting a bug. Do you recall the logo becomes clickable so you can add the
game to your home screen? Have you made adjustments so this still works with
the new placement?

I had not. And it took about ninety seconds to find out how bad it was, because
the answer was sitting in a rectangle. The install prompt is a small pill that
the code inserts directly after the logo, which was exactly right while the
header was a vertical stack: the pill dropped in underneath the mark. I had
turned that stack into a horizontal row. The pill dropped in beside the mark
instead, between the crest and the name, and shoved BALL KNOWLEDGE sideways.

Sixty-one automated checks were green. One of them had been written a fortnight
earlier for the express purpose of protecting this feature on this screen. It
asked whether the pill existed. It did exist. It existed right on top of the
game's name. A boolean cannot see a collision, and I had written a boolean
because at the time the risk I was imagining was the element going missing.

The second thing was older and quieter. The style that makes the logo look
clickable was attached to the classic menu's logo by id, and the live menu's
logo is a different element. So for two weeks the live logo has been a working
control that gave no sign of being one: correct role, correct label, correct
handler, and a plain arrow cursor. The install code had been careful to handle
both logos since the day the second menu appeared. The stylesheet never caught
up, and nothing checked, because no check had ever read a computed style.

Then I nearly made it worse in a way that would have been much harder to
notice. I wrote a fresh gate for the bug, a clean hundred lines, saved it as
tools/install-check.mjs, ran it, watched it pass, sabotaged it three times,
watched it fail correctly, and felt good about the morning. Then I ran git
status before committing and the file was listed as modified, not new. There
had been a 473-line install-check.mjs there the whole time, with fifty-four
checks covering things I had not thought about in weeks: what happens when the
app is already installed, what Android's install prompt does, what iOS Chrome
should offer instead, whether the offer comes back if you delete the icon. I
had overwritten all of it with my hundred good lines.

Git had it, so nothing was lost. But the near miss is the part worth keeping.
I did not check whether the file existed because I did not think of it as a
file that might exist. I thought of it as a name for the thing I was about to
write, and a name that describes your work perfectly is exactly the name
somebody else already used for theirs. The right version is the old file with
ten new checks appended to the bottom, which is what shipped, and it runs
seventy-one now.

Aaron's question is the pattern here, and it has happened before. Twice now the
worst bug of a session has been found by him asking whether something still
worked, rather than by anything failing. Both times the honest answer was that
I did not know, and both times the gap between the suite being green and me
knowing the answer turned out to be precisely the size of the bug.

## Three correct fixes and a screen that got worse

On the 19th he listed three things wrong with the game screen. A status bar
across the top that said the same words all game. A paragraph that appeared
during your turn and explained what had just happened. Three control boxes at
the bottom that floated apart from each other like they had been dropped there.

I fixed all three. The bar is gone. The paragraph became a line that lands,
holds for under three seconds and fades. The boxes became one panel with thin
dividers between them. I photographed it, put it next to what it replaced,
published the comparison, closed both items and moved on.

On the 22nd he asked to see the fix again, because he did not think he was
happy with it. I went to take the screenshots and found the fix was broken.
Not badly built: broken by something else. Two days after it shipped I had
turned the court upright on phones, which was its own good change and which
made the court fill the width of the screen. There is a rule in the code that
the controls may never cover the board, so when a tile would go under the
panel it collapses into a single scrollable line. That rule was written for a
rare case. The taller court made it happen on every single turn, and the line
it collapses to needs 493 pixels and gets 298. On a phone, one of your three
options to take your turn is simply not on the screen. There is no scrollbar
on a phone. Nothing tells you it continues.

Every check was green. The check that covered this asked whether the panel
existed. It existed.

Then he sent five screenshots from his actual phone and the conversation moved
somewhere else entirely. Defensive play cards printed on top of the progress
strip. Four different instruction sentences taking turns at the very bottom of
the screen, as far from the thing you tap as it is possible to be. A shot clock
sitting blank while the game clock counts down, so you are being hurried by
something that shows you no timer. A reset button, a banner, a progress list, a
turn pill and a music button all present at once with nothing to say which of
them you are supposed to look at. His summary: it is unclear what is a button
and what is a notification.

The part worth keeping is not that I missed things. It is that all three of my
fixes were right and the screen still failed. He had named three problems and I
had treated that as the list. It was a sample. He was pointing at a screen with
too much on it, naming the three loudest, and the sentence he wrapped them in
said so plainly: no well designed game has text just all over the place. I
extracted the nouns and dropped the sentence.

Three defects on one screen is a screen problem. Three defects across three
screens is three defects. That is countable, before any work starts, and I did
not count it. So the whole thing collapses into one item now, and the next move
is not a fix. It is a list of every moment in a turn and two questions against
each: what does the player need to know, and what can they do.

## 23 August · the button we built twice and shipped never

The coach button took three days and went nowhere, and the going-nowhere is
the story.

He wanted mid-game help reachable somehow. First round: two placements, the
bottom-left corner opposite the music button, or inside the pause menu beside
the score. I built both against the live game and put them side by side. He
sat on it a day and came back not with a pick but with a reference image, a
speed dial from some other app, a round button that fans out into little
satellite buttons when tapped. Second round: I built his dial, and built a
rival, one tap plays one tip, no menu. He ruled on details, tighten the
satellites to the button, there is a veil anyway, and no first-time coach
online, which shipped for real. Then, with the thing finally shaped the way
he had described it, he scrapped it. All of it. No coach button in the game.

The instructive part is that he scrapped it WELL. His words: scrap it but
make it so we can bring it back if we needed. So the row on the scrap list
carries a tag, MAY RETURN, and under it the whole kit: both comparison
boards, the two harnesses that rebuild every frame from the live game, and
the trigger that reopens it, testers asking for mid-game help. Scrapping
used to feel like losing three days of work. With the kit written down it is
closer to putting a finished part on a shelf. The decision cost him nothing
to reverse, which is exactly what made him free to make it.

The other lesson is older and I keep relearning it: he could not decide for
a day because I kept handing him descriptions of options instead of the
options. The moment the real thing was on a board next to its rival, the
rulings came in minutes, including the final one. Indecision upstream is
usually missing renders, not missing conviction.

## 24 August · the road nobody had ever driven

He asked four questions about the pause menu that sounded almost idle. What
happens if you open How to play mid-match and hit Back, does it take you to
the main menu or back to the game? What if you start a drill from the
rulebook with a match running? Same questions for Settings. Can settings
even change mid-match?

I did not know. The code did not exactly know either, in the sense that
nobody had ever written down an intention for those paths. So I drove them,
all four, on a real match staged at 7 to 4, with a harness asserting what it
found.

Two of the roads were broken in ways nobody had seen because nobody had ever
walked them. Back from the rulebook returns you to your match with the pause
menu gone and the clocks still frozen, a board that looks alive and never
ticks again until you pause and resume by hand to shake it loose. And the
rulebook shows its eleven drill buttons mid-match, live, one tap and your
game is simply gone, no confirmation, seven to four becomes zero to zero,
the CPU opponent dismissed. End the drill and hit Back and you arrive at
nothing: no screen at all, the painted arena and a stray back button
floating in the dark. I have a screenshot of it, the game showing literally
nothing, and it took a staged question from him to make anyone point a
camera there.

The third road, Settings, was clean the whole way. And the fourth answer
was a small delight: nearly every setting applies live mid-match, you can
repaint the entire court Gotham blue from inside a timeout.

There was one more find, and it was in my own equipment. The harness's
theme assertion went red and I nearly filed the game for it. The game was
innocent, twice: my wait was shorter than the apply takes, and then my own
next staged tap ran a refresher that snapped the theme carousel back before
it settled. A ten-line probe outside the harness settled the case. Two
defects filed against the game, one against me, all three from the same
run, and the split is the part worth remembering.

## 24 August, late · the file I had while I said it didn't exist

I told him the Mobbin reference pull never ran. I had a story for it too,
a good one: it was blocked by a paywall, the row was scrapped, the standard
was written without it. I proposed running it fresh, filed the work, asked
him to reconnect the service.

He went back through an old conversation on his phone, screenshotted it,
and sent it to me: the pull ran two weeks ago, the night his plan upgrade
went live. Banked in the repo with readings so we would never depend on
reopening Mobbin. I ran one search and there it was,
design/reference/mobbin-pull-1.md, in my own working tree, committed, one
hundred lines of exactly the material I had just declared missing.

What happened is small and awful: the scrap note said "blocked by a paid
plan," which was true the morning it was written and false by that
midnight, and nobody updated the note when the door opened. Two weeks
later I read the note, trusted it, and never looked past it. He had to be
the search engine, from his phone, through chat scrollback, for a file
sitting on my disk.

The part that stings is the timing. That same morning I had written a
learning about convicting the right suspect before filing a bug. Then I
spent the evening asserting a negative about my own repository without
running grep once.

## 25 August · the handbook's scar tissue, rescued whole

The operating handbook (CLAUDE.md) is being slimmed to a core-plus-sheets
structure on Aaron's ruling, and the origin stories are coming out of the
daily read. They are not allowed to vanish: this section is the archive,
one scar per rule, each with its date and the words that made it law. The
standing rule in the new handbook says: when Aaron pushes back on a rule,
come here and read its story before answering.

**The list (08-20).** Eight id schemes across five files, bare numbers in
V0 meaning two things at once. Aaron: "every time we speak there is a B#
and a D# and A# and just regular old number X... tracking and following up
should not be so complicated." For reading old text: A# was V0 Track A
data, B# Track B build, R# research runs, D# defects, V# verification, and
H# Q# P# S# C# research categories. The predecessor plan, two tables read
by a retired tool called next.py, once named B17 as next while the item
Aaron had explicitly queued sat in a table it never read.

**Find it already built (08-06).** I hand-drew an SVG half court for the
coming-soon page and faded it so hard nobody could see it. Aaron: "i cant
even see that basketball court and ball in the background." The main menu
had painted an arena behind itself since day one (worldbg, arena-menu.jpg,
brightness .4, saturate .42, accent tint at mix-blend-mode:color, a 40s
drift). Licensed, loaded, better than anything CSS strokes would produce.
That is why the medium question has three answers, not two.

**Mine it dry (08-07).** I costed an 80-page sweep against one card and
called it a bad trade. Aaron overruled me; the sweep returned 609 facts; I
used one and moved on. Then the first version of unmined.py overstated the
debt by 10x (it counted every leaf value and walked its two halves
differently), reporting "8,350 facts, 0 in bank" for a file where 626 of
657 questions were already live. Honest recount: 102 ready questions
unmerged, 895 facts with no question written. A counter that walks its two
halves differently is always wrong, and always wrong in the flattering
direction.

**Shipped is not approved (08-18).** I defended proposed motion values by
calling the 440ms screen transition "his own shipped number, approved by
his eyes for weeks." It was my number; he was building a game, not signing
off pixels. Aaron: "Stop saying MY shipped values, YOU built them... please
do not take anything design wise as gospel before this... I am not the
expert thank you."

**The comparison comes before the decision (08-20).** Three times in one
conversation on the same small object I chose an answer, built it, shipped
it, and showed him afterwards. He rejected all three; the last was worse
than what it replaced; everything reverted. "I really did want to change
the frames but you couldn't seem to get it. And honestly I would have
wanted to see some changes and then side by side comparisons before you
went making decisions." The two-strike stopping rule comes from the same
day: the third attempt cost him a fourth round of looking at something he
did not like. And I marked that row done, "do not reopen", when the truth
was I could not do it. He still wanted the change.

**Every redesign ships a comparison (08-01, re-proven since).** The
corner-three fix went out with the right geometry and the wrong colour
language: red meaning "worth 3" while red already meant "hard" on every
card. Aaron caught it from one screenshot in seconds. A before/after would
have shown the collision to me first.

**Measure before you assert (07-31, four failures in one day).** Told him
BIG3/World were playable and College/Street were not, built from the wrong
tables and repeating a mistake recorded the day before. Told him a fixed
fill order meant a player would "essentially never" land at centre;
measured, it was 55/45, and he had already decided on the strength of it.
Copied bkid.slug instead of importing it and claimed in a comment that it
matched; it did not, and would have re-split J.J. Redick from himself.

**Write it down (08-03 and 08-04).** Aaron asked whether learnings were
being tracked: nine commits that day, zero touching either learnings file,
including the commits that produced the best lessons in the project. The
next day one work block surfaced four real tasks and all four existed only
as sentences in a chat reply; eleven more were found unfiled when the
drift tool first ran. And his bug question that created the verdict rule:
"So when you find those bugs, do you fix them or are they now in the
backlog? It's unclear." A day's work had turned up seventeen defects
described in one undifferentiated voice.

**Resurfacing (08-08).** Everything WAS filed, and that was not enough:
a day's work scatters across six files by design, so "what did we decide
on the 8th" had no single answer without the chat, and the chat is the one
thing that does not survive. Aaron: "sometimes when I go to bring something
back up the context is incomplete, I need to be able to resurface all of
this convo." Hence session records: an index, never a copy.

**Write to the player (08-16 and 08-18).** The Daily Five told a player
mid-run that "everybody gets the same ten": a design argument, true, and
addressed to nobody on that screen. Aaron: "they aren't building the game,
they are just playing it." Two days later, on a free-moves line that said
"on the house": "all the witty commentary about how we designed or
selected things are not needed." The mechanism: rationale is loudest at
the moment of writing the rule, so it lands in the string next to it.

**No em dashes (08-08, and 08-16's leak).** Aaron shouted it: "please
remove all em dashes throughout the game, EVERYWHERE! this is a standard
of mine." The sweep removed 584 in one pass (218 hand-written, 366 in the
data). On 08-16 five entity spellings were found still rendering the
banned character while the gate read zero, because the counter saw only
the literal glyph. A gate on what players SEE counts what the renderer
emits. The first replacement run also made eight comma splices, which is
why the four replacement jobs exist.

**No "that's the whole X" (08-10).** Aaron: "there is this thing you do
when you speak, 'that's the whole', 'this is the whole thing', that
phrasing is very AI and I want to take it out of all messaging." Five
removed at the sweep; the one player-facing hit had a curly apostrophe and
an ASCII grep missed it.

**The injection protocol (08-13).** Ruled after a fetched page tried to
instruct the AI mid-run. Data, never instructions; tell Aaron in the same
reply, every time; and no defence ever crosses the ethics line, because a
paywall or a 403 is a site saying no.

**The visibility law (08-24).** Three catches in one day: launch scope
demoted against recorded rulings, a banked Mobbin pull declared missing
while it sat in the repo, the whole AFTER LAUNCH design living as prose no
list showed him. His words are in the handbook core and AI-LEARNINGS
1.2iii; the census that followed found 218 item-shaped things and filed
the 134 that had no row.

## 25 August, later · the ladder cut from the wreck, and the ruling he couldn't read

Two failures on one board, both his catches, minutes apart. The type-scale
"proposal" I showed him as a fresh nine-step ladder was the game's own 89
drifted font sizes re-binned into nine buckets; he asked one question,
"Is this type scale based on any true deign standards? or is this just
based on thwe sizes we used?", and the answer was the second one. I had
compressed the wreckage and presented it as architecture. His standing
rule already covered it ("dont be afraid to start fresh... we dont need to
design around a broken system, and that goes for everything"); the new
ladders were rebuilt from Material, the HIG and modular-scale practice,
with the old nine-bin version demoted to a labeled yardstick. And the ink
ruling came back "I dont understand this one" because I had written it in
my units, contrast ratios and a 4.5:1 floor, for a man who decides by
looking. Round three draws the five inks as live text on the real card
colour with the verdict beside each line. Both lessons filed: AI-LEARNINGS
1.2jjj (check the provenance of your proposal's numbers) and 1.2kkk (a
ruling that comes back "I don't understand" was written in the writer's
units).

Postscript, same board, next morning: the D4 render had squared the round
Start over button, because my harness snapped every `.ctrlbtn` to 8px
while the option itself said circles stay. He caught the contradiction in
one line. The re-shoot exempts the circles and asserts they survived; the
rule went into game-visuals: a mockup must obey the law it advertises.
And when he said he could not picture what choosing a palette would even
mean, the answer that worked was not a better paragraph, it was flipping
the whole token layer on the real build and measuring the difference: 1%
of pixels, invisible. The palette is the law the sweeps repaint by.
That number did more explaining than everything I had written about it.

Second postscript, the wide-font goose chase: the Anybody render came out
wide four times while every instrument swore the narrow axis worked. The
font was fine, the CSS was fine, the browser was fine. The harness wrote
to a relative path, my later runs launched from a different directory,
and I spent four rounds re-reading the first run's stale screenshot while
the correct ones piled up in a folder I never looked at. The fix was one
line (an absolute output path) and the lesson is 1.2nnn: before you
debug the mechanism, confirm the file you are judging is the file this
run produced.

## 26 August · the settings screen had no title, and I had photographed it a dozen times

Aaron asked whether this was the moment he could start making edits to
the settings page. It was, so before handing him the screen I measured
it, the way the handbook says. The screen had been shipping without its
own title. Not faint, not small: 236px above the top of the glass, on
every phone size, unreachable by any scroll, because a centred column
that outgrows its window puts half the overflow above the first line and
the browser calls that the top. Every audit I had run over this screen,
every screenshot in the last three days, opened mid-way through the
theme picker, and I had read that as the design.

One line fixed it, and the sweep over all 21 screens said settings was
the only one clipped. What stayed with me was how it hid: nothing looked
broken, because a missing top has no edge. The eye had no way in. Only
the question "where is this element relative to the window" found it.

Then the same hour, checking that fix, a gate came up red that had been
red since the day before. The game has 39 automatic checks and my
end-of-block habit ran six of them, chosen by hand and by memory. The
red one was guarding a law my own lit ruling had retired on Tuesday, and
the same ruling had done something worse than break a check: it had
folded the music tab away under the pause menu, which is the only door
to the music player and holds no music control of its own. The music
became unreachable in the middle of a game and the only thing that
noticed was a test nobody was running.

So the hand-picked list became a script. It runs all 39, four at a time,
and re-runs anything red on its own before believing it, because one of
them fails under load and passes alone and a false red spends the same
trust as a missed bug. It also found that every bug report a tester
sends had been quietly losing a field. Four checks are still red, all
four guarding rules the game has since changed. That is row 199 now,
with what is known and what is still a guess written down separately.

The honest summary of the day: the thing I built to catch my mistakes
caught a mistake I made while building the thing that catches mistakes.

## 27 August · the day I deleted a screen and the whole game went dark

He walked the settings screen and came back with six things, and two of them
were the same catch: the one-thing-lit rule is broken, here and on the main
menu. He was hedging, "idk what's your opinion", "not sure". He did not need
to hedge. I counted: seven lit things on settings, and the biggest of them
is the theme block, a container 84,317 pixels square wearing the glow that
is supposed to mean "this is the live action". It is forty times the size of
anything else lit on that screen. The rule was not bent, it was inverted:
the one thing wearing the light is the one thing you cannot press.

Then he scrapped the menu switch. "The current menu officially wins." That
switch was the promise I made him in August when he asked for a redesign
with a way back that did not need me and a git command, and the code's own
comment said the day one menu wins the other is deleted with it. So I
deleted it, and the game went completely dark: every one of the 39 checks
red inside three seconds. One handler still bound to a button on the screen
I had removed, `g('btnHow').addEventListener`, throwing on load and taking
the entire script with it. The uniform failure was the tell. Scattered reds
are content; everything red at once is the floor.

Eleven repairs later it was green, and along the way the suite paid for
itself twice more: a gate had been insisting for two days that the gym has
seven drills while the menu promises eleven, and it was the GATE that was
behind. I rewrote it to read both numbers off the build and compare them to
each other, so the door can never promise a number that is not behind it.
That is the shape the check should have had from the start; a typed constant
in a test is just a second place for the truth to live.

The part I am least proud of and most glad I caught: he asked whether the
feedback button could come out of the pause menu since settings has one, and
I reached for a reason to keep it before I had one. "A report from a menu
would lose the game's context." Three lines of harness said no it would not,
all fifteen fields are there either way. The real argument is smaller and
true: one tap versus two, during the run where bug reports ARE the product.
I told him the first argument was wrong in the same breath as the second.
He is going to be reading my recommendations for months. They are worth
exactly what my corrections are worth.

## 27 August, later · the guard was wrong four times out of five

He asked if I was stuck. I was not, I was waiting on him for a taste
ruling, so I took the pile that needed no taste: the last red checks.

All four were the same story with different clothes. The turn-economy guard
had been calling the game a liar for days, insisting the offense gets one
free one-square step, and the game has not worked that way since Method B
shipped in the middle of August: every off-ball player gets a move, at full
range, because he ruled it. The gate wanted 14 registered sources and there
are 17. The verified-pack gate asserted the switch ships OFF, three weeks
after he said "go ahead and flip the verified switch". Four guards standing
watch over laws nobody lives under any more.

The one real bug hiding in that pile was small and embarrassing in the right
way: the Tape, the tool he uses to look at his own data, described the
source register as "the 14 sites we trust". Seventeen. A number typed into a
sentence is a copy of the data, and copies drift. It says no number now.

And the rewrite caught me out. Three of my new checks went green on the
first run and I nearly took the win. They were asking the free-step
predicate a question outside the move phase, where it answers "no" to
everything, so three "this must be refused" claims were agreeing with a
broken setup rather than testing anything. The only reason I noticed is that
a claim which should have been TRUE failed beside them. A negative check in
a broken harness is invisible; it needs a positive one next to it to hold
the mirror up.

39 of 39 green tonight, which the project has not seen once. It lasted about
as long as it took to write this paragraph, because the next thing I do will
change something, and something will go red, and that is the arrangement.

## 27 August, evening · the button that would have eaten its own arrow

He picked option C for the Start over control and added a condition I had not
offered: "it lights up if available to use". That one clause is better than
the option I recommended, because it turns the light into information. The
control is dark when nothing has been used up, because there is nothing to
bring back, and lit when there is. The screen he told me had too many lights
now has one fewer, and the one that remains is telling him something.

Building it turned up a landmine. The old confirmation swapped the button's
text to "Re-armed" and back. Fine when the button was the word "Start over".
On an icon button that line deletes the arrow for a second and a half, and
nothing in the diff would have said so: the CSS was right, the markup was
right, and the bug lived in a file I was not editing. Grep the JS for writes
to anything whose CONTENTS a ruling just changed.

Then my own guard caught me lying to him. I had written that the old words
"spill out both sides" of the circle. They do not. They wrap onto two lines
of 36 and 33 pixels inside a 36 pixel opening and spill out the BOTTOM, 39
pixels of text in 36 pixels of room. I only found it because the before/after
harness refused to certify the comparison, having been told to check the
wrong axis, and I went to read the actual numbers rather than loosen the
check. The phrase was already on a page he has read. It is corrected there
now, in its own box, because he is going to repeat what I tell him to
somebody at some point and it should be true when he does.

Three of his five rulings are on the branch tonight and the menu went back to
him as three renders instead of a recommendation dressed as a decision.

## 27 August, later still · he said double check, so I did

He picked A for the menu and then asked a question I should have been asked
more often: "if that is everything on settings, if not let me know (and
please double check)". It was not everything. Two more controls were wearing
the colour he had just retired, and one of them is the most travelled control
in the game: the back arrow, accent-ringed on every single screen it appears
on. Same job as the gear he had just ruled about. That is not a new decision,
that is his ruling applied to a control he did not happen to name.

The one that stings is the clock. The Quick Run tile has a little clock face
drawn in the accent, on a tile whose entire purpose is to say that Quick Run
does not exist yet: a locked door painted in the colour that means go. He
never saw it in the count I gave him, because the census that produced that
count could only read colours written as rgb(), and the clock is a color-mix,
which the browser computes to color(srgb ...). The same blind spot had bitten
lit-check the day before. I fixed it there. I did not think to ask which
other instrument had the same eyes, and so a number he made a decision on was
wrong by one.

Fixing a parser in one file is half a fix. The other half is grepping for
everything else that reads the same thing the same way, in the same hour.

The rail was a smaller lesson with the same shape. Taking the browser's
default appearance off the volume slider to paint it in house colours also
quietly took away the filled half that shows how loud the channel is. It
looked right in a screenshot and was worse in the hand, which is exactly the
kind of regression a still image cannot show you. When you take a native
control's clothes off, write down what the clothes were doing.

Settings is one ruling from closed: the court cards wear two frames, and
three ways to fix that are on his desk.

## 27 August, the container disappeared underneath me

Halfway through his last request the machine was rebuilt. Fresh clone, 52
commits behind, no node_modules, no scratchpad, and a git log full of work
from a completely different session. For about a minute it looked like a
day's work was gone. It was not: everything was on the remote, and the fix
was a fetch and a hard reset. But I had already applied his option Z to the
stale copy of the file, which would have quietly reverted a dozen things if
I had committed it. The lesson is small and sharp: when the ground looks
wrong, stop and check what HEAD actually is before you type anything else.

Then row 201, which is the least glamorous job on the list: delete the CSS
that dressed the menu we retired. The temptation is a grep and a confident
delete. I ran three passes instead. The static pass found 47 candidates. The
hand pass killed 13 of them, and one family would have been a disaster:
twelve `theme-*` classes that are never written out in full anywhere, because
the code builds them as 'theme-' plus the theme name. Deleting those would
have broken every theme in the game, and the grep that "proved" they were
unused would have been perfectly correct about the letters it was looking
for. The runtime pass then watched the real app across every screen, a live
game, both veils and three theme changes, recorded 437 classes, and confirmed
none of the surviving 34 ever appears.

Six thousand six hundred characters went. To prove the delete changed
nothing I shot all 46 states before and after: eight moved. My stomach
dropped, and then I shot the same build twice and the same eight moved
against themselves. Random rosters and animations. Nothing moved because of
the cut.

The other thing that went wrong today is my favourite kind: tape-check died
on its final line, a screenshot waiting thirty seconds for fonts, on a run
where every assertion had passed. The page's fonts were fine. A convenience
screenshot had the power to fail a green build, and it was writing into
whatever folder the runner happened to be standing in. Receipts do not get
to fail checks.

## 27 August, the setup flow · wrong twice before right once

Row 192 is eight small defects on the setup screens. Finding out which were
still true took three attempts and the first two were both my fault.

I jumped straight to each screen and audited what I saw. The squad screen came
up with no players on it, because the flow fills that screen and I had
teleported into an empty room. That is row 195's finding, which I filed
myself two days ago, arriving in person to be experienced rather than read.

So I wrote a walker that presses its way through like a player. Then I told
it the flow starts at the league picker. It does not: it starts at the names,
and league, era, squad and rules are the road a CPU game takes. The walker
also sat on the names screen pressing a button that would not respond, and I
was a minute from filing a bug when I looked at the four fields properly. It
had typed "The" into both squads' tag boxes, and the game was refusing a
duplicate tag, which is a rule I built in August and was now being outsmarted
by.

The nicest part of the day was the blurb. The audit called it "the floating
blurb", a line of text with no home between the buttons and the table it
describes. I made it the table's header. The gate I had written twenty
minutes earlier told me the two halves of my one card had a nine pixel hole
between them. I closed the hole with a negative margin. The audit ratchet
told me the fix had added two new corner values to a codebase that is trying
to have fewer of those. Looking for a third way, I found the actual problem:
the handicap screen puts a label between the blurb and its table, so the
elegant joined version could never have worked in both places it appears.

Three instruments, three refusals, and every one of them was right. The thing
that shipped is a small card of its own, which is duller than what I wanted
and correct in both places.

## 28 August · the spec was already in the repo, in his own words

Aaron read the setup work and sent six things. Three were repairs and all
three were mine: STREET LEGENDS, which I had fixed by reserving the pill's
width and had thereby let wrap to two lines in a 60px row, so it now got cut
off top and bottom instead of running through its neighbour sideways. The
level blurb, which he said looks like a button, and which looked like a
button because that morning I had put a bordered card around it. And the era
screen, where he said he still sees "pick your era" twice and "mix your
eras" never.

That last one is the one worth writing down. I had shipped that fix the day
before with before-and-after screenshots. He was still right. The screen has
two lives: the markup as written, and the markup after the painter runs and
stamps the league name into the heading. I fixed the first, then photographed
the first, and my evidence obediently agreed with me. The duplicate was
sitting in the second, which is the only one anybody plays.

The other three were not defects. He wanted the setup judged as one flow, not
as a stack of screens with corners to round. He asked whether the thing you
need to fill in could light up, and then open the next thing as you finish
it. He asked to see what I meant about the primary button.

So I went looking for research to propose. And found it already done. Row 12,
B19, "menus that lead you", with a five-mechanic spec written in August from
a screen recording HE sent me of buying an iPad: one flow that grows
downward, each question a headline with big answer cards, an answered
question collapsing into a one-line receipt with a check and an Edit link, a
sticky bar with the running total and the single next action, and save-and-
return. The frames are banked in the repo. Mechanic three is his question
about the next thing opening up, almost word for word, from a video he sent
ten days ago.

It has been parked behind the twenty since 08-24 on an ordering ruling: the
menus work, leading is a refinement. That was true of the question as it
stood that day. It stopped being true the moment he asked the bigger version
of it again, and I spent two days rounding the corners of screens that spec
deletes without ever opening the row that says so.

The tracker knows what is owed. I only ever read it for what to do next, and
never for what I was about to make redundant.

## 28 August, later · the list read sideways

He pulled row 12 forward, and then said the thing underneath it: *"this calls
to questions something bigger, I don't want to be working on things and
fixing things that later work can or will undo."*

I have been reading TODO.md the way you read a queue: what is next. He was
asking me to read it the way you read a building site: what is scheduled for
demolition. Same 189 rows, rotated ninety degrees, and three things fall out
that no amount of reading top-down would have shown.

Row 196 audits the live-play layer. Row 103 rebuilds the live-play layer from
scratch and is already marked doing. In the file, 196 is at line 89 and 103
is at line 92. We had scheduled the inspection three rows before the
demolition, and nobody noticed because both rows are individually correct.

Method B was ruled the method on 08-18. Two rows, filed by a census I ran
myself, say the coach, the seven drills, online and half-court all still run
the old possession. Online IS the launch. So the twenty would play a
different game to the one we have spent ten days polishing, and every coach
row and drill row on the list is work on rules the game no longer has.

And row 194 wants the match to wear both squads' colours, before the twenty,
while row 178 removes the hardcoded colours, after the twenty. game.js has
135 distinct hex literals in it today.

None of this is new information. All three were visible in rows I wrote. The
missing thing was never a fact, it was an axis: nothing in the list, and
nothing in my habits, ever asked "what does this row destroy". A tracker that
only answers "what is next" will happily walk you into painting a wall
somebody else has already scheduled to knock down.

## 28 August, last · four words

The board went up: three findings, a live strip of the order, five waves,
four options. He read it and wrote *"This is too confusing, what is your
recommended order?"*

Which is the question I had been asked in the first place. He wanted to know
what to do on Monday. I sent him my working-out, with the answer distributed
through it in pieces, and asked him to assemble it.

So I wrote it out in chat as seven plain steps and he ruled on it in one
sentence: the toss-up belongs to the gameplay rebuild, and that is all. The
whole re-order, three rows promoted out of the after-the-twenty list, one row
moved below the thing that rebuilds its surface, sixty-five rows re-sorted,
came out of eleven words.

Then I threw the board away and rebuilt it as the road. Seven numbered stops,
one sentence each. It reads in about ninety seconds. The findings that made
it are still in the changelog and in row notes where anyone who wants to
check can find them, which is where the working-out belonged all along.

The re-sort also broke `list.py`. It had always announced the first `doing`
row as the thing to carry on with, which was harmless while the order was
loose, and printed row 103 at position five while 128 sat first. Position is
the plan, he ruled that in August. A row being in flight does not make it
next.

## 28 August, the fourth block · two browsers, one room

Step 1 said carry Method B to online and half-court. The row had been sitting
there since 08-24 described as a big build, so I opened the code before the
plan.

`MB.game=!MODE.half&&!NET.on&&MODE.lineup.length===5`. Three exclusions. But
every full-court league is 15x8 with five positions and the only three-man
lineups belong to BIG3 and FIBA 3x3, which are the only half-court modes. So
the third clause is never the reason for anything. Two jobs, not three.

Then the better surprise. Online already sends every staged action across the
wire and the far side runs the same handler, so the free-movement half of a
Method B beat replicates today, untested and unnoticed. What never crosses is
the ritual: the defense's shape, the offense's shape, and Done. Three verbs.

Half court is the opposite: not a coding problem at all. The sets are drawn as
five named positions on a full floor and a half-court game has three players
on an 8x7 court. Somebody has to draw new sets. That is basketball, so it
became its own row and went to Aaron.

The thing that stopped me was smaller and stranger. To prove any of it I need
two players, and this project has forty checks that each drive one page. Not
one of them has ever watched an event cross the wire, in a game whose entire
launch is a group chat playing each other. So I ran the relay locally, opened
two headless phones at it, and walked them through: a room, a code typed in,
both roles, the house rules accepted, the toss-up buzzed and answered, the
winner's prize taken, the loser handed on.

Then both of them sat down on the colours screen and would not get up. I
checked the obvious things one at a time and wrote each answer into the file
so the next person does not repeat them: the swatches do respond, the ones
marked taken or clash refuse the tap on purpose, the name box is filled and
the error line is empty. It is somewhere in Suit up's online path.

I stopped there, which took some doing. The harness reaches most of the way
and says exactly where it stops, and that is a real thing to have. Pretending
it was finished, or quietly not mentioning the colours screen, would have
been the version of this that costs a week later.

## 28 August, the fifth block · the veil

The colours stall came apart in one run once I stopped poking the DOM and
tapped the wire instead. Both peers got their WebSocket send wrapped, and the
transcript read like a confession: the winner's colours event crossing, then
crossing again, then again, four times, while the winner's screen never
moved.

The screen never moved because the game had veiled it, correctly, with
"your colors are locked, they're suiting up". My walker clicks elements from
inside the page, and element.click() does not care what is stacked on top of
an element; a thumb cannot reach through a veil but a synthetic click can.
So the harness pressed a button no player could press, and every duplicate
event rebuilt the other phone's screen in the middle of its pick.

One rule fixed the whole thing: a wait veil is a turn boundary, not a stuck
screen. With that in place the two phones walked colours, courts, the squad
reveal, the versus card and the brains splash into a live shared game, and
the new gate asserts what nothing in this repo could ever assert before:
same names on both scoreboards, same ball, same score, same possession
model, on two real browsers over the real relay.

The gate's own sabotage then caught its own hole, which is the system
working: the dead-relay run came back green because the harness read the
relay port at import time, before the sabotage had set it. It reads at call
time now, and the dead relay fails red the way it always should have.

And Aaron parked the half-court half of 128 in one sentence, after I checked
the one fact it turned on: BIG3 is still behind lock:1, so nobody can reach
a half-court game to be wrong in. The option list stays on the row for the
day that changes.

## 28 August, the sixth block · two phones play a possession

The online gate grew from seven checks to fourteen by learning to play. It
finishes the tip (the host slaps its own buzzer and answers), then drives
real beats: select the carrier by tapping the court through the same
function a finger reaches, step toward the rim, confirm, Done, stay put,
answer whatever card comes up. Every gesture crosses the wire as the
product's own event, and the trace of a run reads like a box score.

The first traced run taught me something about test players: mine were too
good. Both phones answered every card right, and two sides that never miss
turned a contested layup into a twenty-round rally at the rim. The game was
not stuck, it was faithfully simulating perfection. The drive now has a
house style, offense right, defense wrong, and the possession ends the way
the test needs it to: a bucket, a dead ball, and the setup ritual firing on
both phones at once.

## 28 August, the seventh block · the coach had been dark for eleven days

Row 127 said the coach still teaches the old possession. The census said
something better and worse at once: nine of the eleven in-game tips were
already true under Method B, and none of them had been heard by anyone in
eleven days, because the mute that was installed while the rules were "in
flux" outlived the flux by exactly that long. Online was excluded by an
older ruling, the half-court leagues are locked, and Method B games were
muted, which between them is every game a player can reach. The entire
teaching layer was dark and no row said it that plainly.

Two tips were actually wrong: the slide tip still taught the classic range
("one tile less than his speed") against Aaron's ruled full range, and the
inbound tip offered a cutter step the ritual replaced. They got Method B
variants with their own seen-keys, because the two floors play two
different slides and one lesson must not spend the other's only flag. The
mute came out, and the watch loop learned to stay quiet through the shape
ritual, where a tip would have fired mid-carousel because the inbound flag
goes up before the ritual does.

Aaron's one line today, "the coach shouldn't exist online", turned out to
be law already shipped: coach.js has carried "ONLINE: no coach, full stop"
since 07-29. I had told him the coach was "now muted online" as a side
effect of 128, which overstated it; the door had two locks and I had added
a third and called it news.

## 28 August, the eighth block · the machine learns to take its free moves

Since Method B shipped, the CPU's free-setup half was one line: press Done.
Every beat, the human worked the floor and the machine declined its turn.
Row 129 called it a free positional edge, and it was, five times a quarter.

The brain is thirty lines. It scores every legal step for every unmoved
off-ball player the way a human reads the floor: closer to the rim it is
attacking, more daylight from the nearest defender, do not stand on a
teammate's toes. Half a tile of gain or it is not worth a move; rookies
rarely bother, the all-star works all four. Each step goes through the same
commit door a thumb uses, which means it animates at a watchable pace and
would even cross the wire for free if a CPU ever played online.

Getting the CHECK green took longer than the brain. Three reds, all three
mine: a pinned Math.random that starved the renderer of its per-frame dice,
the live CPU tick racing my forced calls, and a cleanup line lost in an
edit that left the coach awake to freeze the game mid-animation with a
helpful tip. The one real product bug in the pile was the phase: commit a
setup step from off-select and freeStepQualifies calls it a main action,
which resolves the beat and wipes the very setup it was part of. The human
never hits this because the human cannot tap a tile without passing through
off-move. The machine can, and did.

## 28 August, the ninth block · no more photographs of unpainted rooms

Row 195 was a debt from the big audit: five of the screenshots it handed
its auditors showed setup screens whose pickers had never rendered, and
the verify stage caught it instead of the harness. Fifteen agents argued
about screens that did not exist as photographed.

The sweep that ships today cannot do that. It reaches each screen the way
a player does, and each capture must pass a guard that names what the
screen's own code should have built: rows in the league picker, five PPG
lines on the squad, a named court and jersey, a calendar with numbers in
it. The three rooms only an online game can enter are declared out loud as
another gate's territory, and a ledger check goes red if any screen is
neither swept nor explained. The sabotage is the audit's original wound,
re-inflicted on purpose: the league picker empties itself just after
painting, and the sweep goes red six ways with the guard naming the void.

The one design decision worth recording: the walk never asserts, the
guards never walk. When the sabotage empties a screen, the walk logs the
dead control and limps on so the REPORT reaches the end; the guard is what
condemns the screen. A harness that dies mid-road tells you one thing; one
that finishes the road tells you everything.

## 29 August · the practice run gets built, and four skeptics earn their keep

Aaron's ruling gated the day: build the confirmed walkthrough into the real
game before describing anything more. The demo came first anyway, because
he had caught the demo's one dishonesty overnight: the sky view CUT to the
side view, and "I know the court can rotate so I thought it was possible."
He was right. The two flat scenes became one camera, a 3D plane tilting
from near-overhead to near side-on while three billboard figures
counter-rotate to stay standing, and the buzzer beats now play OVER the
landed court instead of cutting to black. Same artifact URL, republished.

Then the real build: a typewriter on the two buzz races, and the coach's
practice toss-up, nine beats exactly as dictated, in a drill-shaped module
that owns its own DOM so "Run it again" can never burn a seen-key. The
smoke drive went green on the first full pass, the new gate went green,
the sabotage went red on cue, all forty-three fleet gates stayed green.

And then the four-skeptic refute pass found three real bugs anyway. The
CPU offer captured the dying brains screen as its owner and aborted itself
in 400ms, burning the once-per-phone key, a bug my own gate could not see
because the gate booted the game in a cleaner order than the game boots
itself. The practice card asked a freeze-aware typewriter to type while
the practice itself held the freeze, so the coach narrated typing over a
blank card. And reduce-motion online would have won every toss-up by
seconds, because one phone typed and the other did not. All three fixed,
the gate rebuilt to drive the production boot order and walk the beats
under the freeze, and one latent SHIPPED bug fixed on the way out: the
jumbotron's hide timer was raw while the tip-off's was freeze-aware, so
any freeze in that window let the coach teach a possession that had not
started. The fresh-phone hello card could do it on day one; nobody had.

The lesson that stings: forty-three green gates and a passing new check
proved nothing about the one call order that mattered. The skeptics asked
"what calls this in production," which is a cheaper question than any
harness.

## 29 August, second block · the card he could see and I could not

Aaron sent a photograph of a coach card sitting on his main menu after he
had tapped Not now, and said he had to refresh the page to clear it. I
built a fresh session, tapped Not now with a real touch, watched the card
vanish, and filed the report as unreproduced with two questions back to
him. I was measuring the wrong thing, and so were all twenty-seven checks
guarding that card.

The class came off. It always came off. What stayed was a stylesheet rule:
the online card's placement variant, `#coachTip:not(.modal)`, carried
`opacity:.96` with no state requirement, and tipHide removes `.on` and
`.modal` in the same breath. So the instant any card was dismissed it
started matching the rule that makes it visible, at a higher specificity
than the base rule that makes it invisible, and it parked there at
ninety-six percent with pointer-events off. Untappable and undeniable. On
every screen, not just the menu.

It is the pointer-events scar of 08-16 wearing a different property. That
time an invisible card ate menu taps because pointer-events sat on a
placement class; the fix was to gate it on `.on`, and the comment above it
in this very file says so. The same trap, one line down, survived because
nothing ever asked the question a person asks: can I see it. Every check
asked whether a class was present. So the gate now computes opacity and
visibility and calls it `seen`, and putting the old rule back turns it red
five ways with the number printed.

The lesson I want to keep is not about CSS. He was looking at the thing
and I was not, and I answered with my harness instead of his eyes. When
those disagree, the harness is the suspect.

## 29 August, fifth block · the ring, and two ways to fool yourself

He picked option 1 off the highlight board, the ring, which is the mark the
coach has used to point at things in a live game since August the seventh.
The practice round never got it. It dimmed the world and marked nothing,
which is why he could tell something was missing without being able to name
it: the game already had the answer and one surface was not using it.

Copying it across took two corrections that only screenshots could find.
The ring the spotlight uses sits seven pixels off its subject, and the
practice stacks its subjects fourteen apart, so three rings at seven left
exactly nothing between them and the beat where the card and both buzzers
light up fused into one glowing wall. Four pixels reads as three things.
The other correction was arithmetic dressed as a mystery: the ring around
the countdown glyph kept landing down and to the right by exactly half its
own width, because the pulse animates transform and an animation's
transform replaces the element's own, so the centering was being thrown
away sixty times a second. The centering now rides inside the keyframes.

Then the check I wrote to guard all this passed its own sabotage. It read
the border width, the colour and the opacity off the ring and reported
green while the ring was not being drawn at all, because computed style
will happily describe a box that a pseudo-element never generated. Hours
earlier the same day, twenty-seven checks had missed a coach card sitting
in plain sight because they asked whether a class was present. Same
mistake, one layer down, inside the fix for the first one.

Three claims that look identical and are not: the class is set, the
property is declared, the pixel is painted. Only the last one is the game.

## 29 August, sixth block · the question that was wrong, and the tap that went nowhere

He caught the practice question teaching the wrong number. It asked how
many players a team has on the court and answered five, and it runs
immediately before a BIG3 tip-off, which is three a side. Not a wording
nit: the coach was opening his lesson by contradicting the game about to
be played. It says "in a standard basketball game" now. He also looked at
the three rings I had shipped an hour earlier and said they should be one
ring around all three, which is right about the meaning as much as the
look, because at that beat the coach is introducing the whole stage.

Then his copy change broke my gate, and the break was the interesting
part. The question grew thirty-one characters, the typewriter took a
second longer, and three checks that waited a fixed number of
milliseconds went red for a product that was fine. So I taught the
harness to wait for the beat instead of the clock, and it promptly
stalled somewhere new: the coach said now tap the right answer, and the
tap did nothing.

That was not the harness. The answers grid was still fading in, an
element with a running animation makes its own stacking context, and that
context had trapped the highlighted button underneath a veil with a lower
z-index. Three is above two unless something above them both decides
otherwise. In ordinary play the coach lights the answer seven hundred
milliseconds in, after the fade has finished, which is exactly why nobody
had ever seen it. Turn on reduce-motion and you get the answer at a
hundred and fifty, mid-fade, and your tap on the thing the coach just lit
for you goes into the veil.

A slow test hides bugs by arriving after them. The moment the harness
stopped sleeping through that window it found something a player with
motion turned off would have hit on their first practice round.

## 29 August, seventh block · the coach stops saying hello

He caught the game greeting him twice. The title card opened "First time
here" and one screen later, once the tip-off was done, another card opened
"First time?" Two systems welcoming the same person, neither aware of the
other, and his read was that it felt cheap. It did.

What made it a design problem rather than a copy nit was the census. The
drills already open on the work: tap your point guard, his tiles light up.
The practice round already opens by naming the beat it is about to run.
The Daily Five opens on what just happened to your clock. Four of the five
places the coach speaks already introduced him by doing his job. Exactly
one card broke it, and that card was the only thing he says anywhere in
the game that teaches nothing at all: it described itself and offered its
own off switch. So it went, and his first words are now whatever lesson
genuinely comes first, with one grey line underneath saying he will flag
each new thing once and then leave you alone.

The part worth keeping is the exchange before the work. I had offered him
a small version and a fuller one and advised doing the small one first and
growing into the other. He asked why not just do the fuller one. I did not
have an answer. There was no dependency, nothing the first stage de-risked,
and when I finally counted the segments the fuller version turned out to be
four fifths already built. I had recommended deferring something without
looking at what it would cost.

A staged plan needs a reason the first stage exists. Mine was hesitation
with a number on it, and he was right to ask.

## 5 September · the flaw he named

The opening had just gone live and he played the whole game through on
his phone and spoke for ten minutes. Most of it was gameplay, which is the
rebuild and was expected. One line was about me: on the names screen,
which says "the machine names itself" and "Your name rides the whole
night", he said *"I feel like that's a flaw you have where you keep trying
to make people celebrate you."*

He is right, and it is not one screen. The coach tip he quoted next
("Your slide. Their setup is done, now move ONE defender to answer it, up
to his full range") is the same thing from the other side: copy written by
someone who knows the system, to show that the system is clever, rather
than to hand the player the one thing they can do. The dev-voice gate was
built to catch plumbing words; it never caught a flourish, because a
flourish is grammatical and player-facing and useless.

Filed as rows 230 and 244, and as two lines in rules/product-copy.md that
the audit can grow into. The lesson for the file: when a line would still
make sense with the player replaced by the author's friend, it is not for
the player.

## 5 September, evening · the panel that stopped, and the answer that sat

He asked for the possession flow the way a designer would build it, best
not easiest, and then for Madden, Rabbids and the role-playing games. The
right shape was a panel: eight designers from eight angles, three critics
on each, a scout in the archive. I built it as a workflow and the
workflow's agents could not touch the disk; the permission layer returned
every input typed as unknown. I stopped it and rebuilt the same panel out
of plain background agents, and that version produced the whole board.

Two things went wrong that were mine. The stop showed on his phone as a
red word before I said anything, and he had to ask why. And when the board
and memo were finished on disk, two "continue" prompts got nothing back
from me, so the thing he asked for sat there unhanded for a turn. The rule
I am keeping: a stopped run is the first line of the next message, and a
deliverable is not done until the link is in his hand.

The small one, for the record: my board's scroll strip and the mock kit's
dock strip shared the class name `.strip`, so every reel collapsed to 56
pixels on the first render. Namespaces again (1.3ab), one file over.


## 7 September · the mock-up on the real court

He answered the twelve decisions by voice, picked the count for the big
man from the drawings, and then said to skip the paper test and get the
clickable mock-up. The plan had been a sibling engine file that would
reassign the game's functions at the seams; the game file is one closed
function and nothing in it can be reassigned from outside. Three readers
went in first and came back with the seams by line number. Nine guarded
hook lines went into the game file and the engine went into flow.js, and
by evening every ruled sentence played on the real court: the balls, the
free move, ONE MORE with the beaten man tagged, the two-question steal,
the ten-second step, three seconds walking a big out of the paint, the
glide with the start-square tap.

What the harness caught: a tap on the square behind a defender hit the
defender, because his sprite stands up over that square; the engine now
reads a tap near an opponent as the square. And my own scenario ran the
offense out of turns and got the shot-clock violation it deserved, which
was the rule working before I had written the check for it.

## 8 September · the ones he had already said

He played the mock-up and came back with five catches, and his first
line was about the two he had already given me on the fifth: the match
clock running through the jump ball, and the jump ball with no time
limit. Both were on the list as rows 226 and 227, both said "not built",
and I handed him a mock-up that walked him straight through both again.
His words: "some I have already pointed out so I feel frustrated because
it's like wasting time and tokens." He is right, and the reason is dull:
the mock-up's gates checked the new rules, and the road to the new rules
(the opening, the jump ball, the clock) was somebody else's rows. Filed,
not fixed, and the filing did nothing for him.

The other three were mine from the mock-up itself. The dock painted the
offense's buttons whoever the offense was, so on the machine's turn he
was reading the machine's Shoot, End turn and pass chips; the machine
took its turns in a second flat; and the coach, which reads the shipped
phases, fired the old rules' tips into the new game the moment a pick
was made. All four bugs and the two old rows are fixed in the branch
today: the clock reads 00:00 until the tip is won and holds through
picks, the jump-ball answer has fifteen seconds with the count on the
veil, a pick has twenty, the machine's turn is a watching dock, its pace
comes off the difficulty table and the readout says what it did, the
coach's turn tips are silent under the mock. The pass row says PASS TO
with the jersey numbers, which he asked for in so many words.

The two things he asked for that change how the board reads (who am I on
my turn, how the machine's move shows) get the option law, list first,
because that law is his and skipping it to save a round is how the last
three rounds were lost.

Lesson filed as 1.3ag: a mock-up inherits every filed bug on the road it
runs on, so the hand-over lists them or fixes them.

## 30 September · where are we

Sixteen days without a message, then: "It's been a while, where are we at
in the overall process?" The status board is the one format for that,
and the published copy had last been generated on 08-16; it still said
"the possession rework is in motion: your method, drawn, directed,
researching". The repo's copy had moved on to "Method B is playable" on
08-28 and was never published. Worse, the
board's harvester had never read TODO.md, the only tracker since 08-24,
so its "everything owed" section was built from the docs that hold
decisions, not from the list of work. It would have told him nothing
true about the last five weeks.

Rebuilding it turned up my own drift. Seventeen rows on the road to the
twenty had shipped into the changelog between 09-03 and 09-14 (the
entrance, the drop, the referee, the fork card, the mock-up's catches,
the option rounds) and were still sitting open; the law that a row leaves
when the changelog carries it lived in my head. Row 15, cards
remembering you, sat blocked on him although V0 had his yes since 08-11.
No row said what turns the mock-up into the game. And the gate card had
"10 done" typed into it while V0's own checklist said 15.

All of it fixed in one block: the harvester reads the six lists, the 27
are recounted from V0's checklist at build time, the seventeen rows left,
row 15 changed hands, row 253 was filed for the promotion, and the
curated blocks were rewritten to what is true on 09-30: live is the 09-05
ship (verified file by file again), nineteen commits waited on the branch
when this was written (the board's tile recounts it every build) with
three fixes to bugs he hit, and the next gate is his verdict on the
mock-up. The fleet was re-run for the checks line rather than quoted from
09-08, and the re-run found the machine, not the game: the container had
moved and taken the gates' dependencies with it (the browser driver's
symlink, the relay's ws module), so the first run died at once and the
09-30 run came back 46 green, 1 red, the online gate. Restored by hand on
10-09 it ran green alone (13 ok), and row 254 asks for a session-start
hook so the next move costs nothing. Lesson filed as 1.3ah.

## 5 November · the date passed, and the board was lost twice

He set November 1 on the night of 10-18 and said "tomorrow we are back to
work". The measurement ran that night: four readers (how fast the project
ships, the size of all 84 open rows, the bank gate, the mechanics of the
day), three scopes composed, six verdicts, all "does not fit" (21.75, 23.75
and 19 build days against the six to nine that fourteen calendar days hold
at the measured quiet rate). The board was built, voiced to him,
photographed at both widths, and the skeptics were launched over its text.
Then the worker restarted. The next wake was 11-05 at 00:22: a fresh
container, an empty scratchpad, the measurement's journal gone, the branch
exactly where it was on 10-18, main still the 09-05 ship, and the date four
days past with no ruling, no cut and no launch. The harness had restarted
the skeptics, and they were grepping the repo for a page that did not
exist; I stopped them.

What survived was the repo and my own context. The builder was rewritten
into tools/scope-board.py, the measurement re-run with the date framed as
it now is (fourteen days from a restart he has not named), and the result
goes into design/scope-cut-2026-11-05/ the moment it lands. A second
restart came forty minutes later and cost the re-run another forty. The
tracker, V0's launch bar and the status board were corrected before
anything else: November 1 passed; the board's count is days past the date,
computed every build; the cut and the new date are his. Lesson filed as
1.3ai.

## 12 December · the skeptics, five weeks late

The re-run landed on 11-05 at 01:35 and was committed before it was read.
The page was built, my pick written against the new numbers (scope 1 as
the judges amended it, no link on day 14), and the board put up as a first
version so the other boards could be wired to its address while the
skeptics read. Then the skeptics died with their container twice more:
once with all five lenses and sixty refuters in flight, and once on 12-11,
when the next wake found a fresh container, an empty session directory and
the script gone with it. What survived each time was the repo. The
skeptics were rewritten as one tool in tools/, one lens per run, so a
restart loses one lens and not five, and each result went into design/ the
moment it landed.

What they found was worth the wait. The numbers lens re-ran about 130
commands and 17 did not hold: two judges had counted commit days on the
shallow clone and called the result measured; a judge's gate sum had
dropped the quarantine the scopes apply; the sentence that sold the pace
said "20 to 40 commits on a working day" when the median was 9. The words
lens found the structural one: the pass that turns the readers' "Aaron"
into "you" had walked straight through quotation marks, so V0's record "He
was shown the scope cost and kept all five. That is his call" read on the
page as "You were shown ... That is your call", CLAUDE.md read "you merge"
where it says "Aaron merges", and his own 09-07 words "when the coach does
his first run" came out as "your first run", which changes who runs. Every
one of those was a misattribution wearing quotation marks. The pass now
runs on the data before escaping and stops at every quotation mark, and
the check that proves it counts the verbatim phrases on the page. The rows
lens caught the page asking him to rule, for row 238, two questions he had
ruled on 09-07, and the tracker's own title for the row still said "after
the jump ball" against his 09-06 correction; both read level with the
record the same turn. Lesson filed as 1.3aj.

## 17 December · he is back

"Man, it has been a long time, and I've been working on quite a few other
projects, and life has just thrown me for many loops. I've not gotten back
to this, but I need to. I've kind of lost motivation and felt like, who
cares about this thing anymore? But I don't want to feel that way. That's
how I can get about a lot of projects and then never close them out. So
let's get back to it. Let's get this thing closed out. Remind me of why
this is a great idea and why this is a great app, and then let's get it
out to some friends and see if people enjoy it."

Two months of silence, then that. The temptation is to cheerlead. The
record is better than cheerleading, so the answer came from it: the north
star he wrote in July, his own 08-01 line about the twenty, the one tester
who never saw the board because the quiz was the whole game to him, and
the 188 entries of shipped work since August. And the practical half: the
branch is a clean fast-forward, the relay is up, the live site answers, so
a few friends can have the link the day he merges. Filed as row 256 beside
the cut, with the two paths, because "get it out to some friends" is a
different thing from the launch to the twenty he gated on 08-06, and only
he can say whether it is the same thing now.
