/* ROW 233: "SKIP REMAINING TIPS?" KEPT COMING BACK AFTER SKIP TIPS.
 *
 *   node tools/coach-skip-check.mjs       (needs docs/ served on :8899)
 *   python3 -m http.server 8899 -d docs &
 *
 * Aaron, 09-05, on his phone: "I kept getting skip tips, kept popping up out
 * of nowhere. I don't know why I would hit skip tips, but then it would pop
 * up again. I would hit it again. It would pop again."
 *
 * The confirm (#skipveil) is raised by exactly one thing, a tap on a tip's
 * "Coach off", so for it to come back a tip had to come back first: "Skip
 * tips" turned the coach off and the off did not hold. The one switch the
 * coach keeps is bk_coach in localStorage, read fresh on every tip; when the
 * phone's storage refuses the write (private browsing, a full quota, a
 * "block all cookies" setting where every localStorage touch throws), the
 * write fails silently and the next tip arrives with its own Coach off.
 * That is the failure class V0 D25 already fixed for the seen-keys with
 * memSeen; the switch itself had no in-memory half. This harness proves the
 * loop on a storage-dead phone, then proves the in-session mirror ends it.
 *
 * Checks, phone-sized, real taps on real coordinates:
 *   1-5   working storage: Coach off asks, Skip tips turns the coach off, the
 *         open tip goes with it, five more tips the game would raise show
 *         nothing, the confirm never returns
 *   6     one tap on Coach off is one ask: the element listener and the
 *         document's capture-phase backup both fire, and the second must be
 *         a no-op (one click sound, not two)
 *   7-10  storage dead: the same taps, and the off must still hold for the
 *         session: no tip, no confirm, no loop
 *   11    the Settings switch still brings the coach back after Skip tips
 *
 * Break-it, proven 2026-12-17 (each alone turns the run red):
 *   drop memCoach from coachOn()/coachSet()   -> checks 8-10 fail (the loop)
 *   drop the already-open guard in askSkip()  -> check 6 fails
 */
import { chromium } from 'playwright';

const BASE = 'http://127.0.0.1:8899/play/';
let pass = 0, fail = 0;
const ok = (n, c, d = '') => {
  if (c) { pass++; console.log(`  ok   ${n}${d ? '  ' + d : ''}`); }
  else { fail++; console.log(`  FAIL ${n}${d ? '  ' + d : ''}`); }
};
const b = await chromium.launch({ executablePath: '/opt/pw-browsers/chromium',
                                  args: ['--no-sandbox', '--mute-audio'] });

async function fresh(deadStorage) {
  const ctx = await b.newContext({ viewport: { width: 390, height: 844 },
                                   isMobile: true, hasTouch: true, deviceScaleFactor: 2 });
  const p = await ctx.newPage();
  p.on('pageerror', e => { fail++; console.log('  FAIL page error  ' + e.message); });
  if (deadStorage) {
    /* the "block all cookies" phone: every touch of localStorage throws, as
       Safari does with storage blocked; the game's try/catch wrappers see
       nothing but the catch */
    await p.addInitScript(() => {
      Object.defineProperty(window, 'localStorage', {
        get() { throw new DOMException('The operation is insecure.', 'SecurityError'); }
      });
    });
  }
  await p.goto(BASE, { waitUntil: 'networkidle' });
  if (!deadStorage) {
    await p.evaluate(() => localStorage.clear());
    await p.reload({ waitUntil: 'networkidle' });
  }
  await p.waitForFunction(() =>
    !document.getElementById('screen-load').classList.contains('on'), { timeout: 8000 });
  await p.waitForTimeout(400);
  /* a real CPU game: the one place a tip legitimately exists (the D25
     janitor reaps a pause-card raised anywhere else) */
  await p.evaluate(() => {
    const K = window.BK.coach;
    K.startGame({ league: 'nba', decade: 'ANY', target: 11,
                  rosters: K.pickRosters('nba', 'ANY') }, true);
    window.BK._show('game');
  });
  await p.waitForTimeout(1200);
  /* count the click sound: one per ask is the contract of check 6 */
  await p.evaluate(() => {
    window.__sfx = 0;
    if (window.BKAudio && BKAudio.sfx) {
      const real = BKAudio.sfx.bind(BKAudio);
      BKAudio.sfx = function (n) { if (n === 'click') window.__sfx++; return real(n); };
    }
  });
  return p;
}
let probe = 0;
const raise = async p => {
  await p.evaluate(n => window.BKCoach.tip('probe' + n, '<b>Probe.</b> A tip so the exit exists.', true), ++probe);
  await p.waitForTimeout(300);
};
const tipOn = p => p.evaluate(() => !!document.querySelector('#coachTip.on'));
const veilOn = p => p.evaluate(() => !!document.querySelector('#skipveil.on'));
const tapSel = async (p, sel) => {
  const box = await p.evaluate(s => {
    const e = document.querySelector(s); if (!e) return null;
    const r = e.getBoundingClientRect(); return { x: r.left + r.width / 2, y: r.top + r.height / 2 };
  }, sel);
  if (!box) throw new Error('nothing to tap at ' + sel);
  await p.touchscreen.tap(box.x, box.y);
  await p.waitForTimeout(350);
};
/* what the game does after a skip: keeps finding moments and offering tips;
   with the coach off every one of them must stay silent */
const stayedSilent = async p => {
  let shown = 0, asked = 0;
  for (let i = 0; i < 5; i++) {
    await raise(p);
    if (await tipOn(p)) shown++;
    if (await veilOn(p)) asked++;
    await p.waitForTimeout(800);   /* one janitor tick and a bit */
  }
  return { shown, asked };
};

console.log('\nWORKING STORAGE: SKIP TIPS ENDS THE TIPS');
{
  const p = await fresh(false);
  await raise(p);
  ok('1 a tip is up in a real game', await tipOn(p));
  await tapSel(p, '#coachTip .ct-off');
  ok('2 Coach off asks the question', await veilOn(p));
  const sfx = await p.evaluate(() => window.__sfx);
  await tapSel(p, '#skipYes');
  const after = { veil: await veilOn(p), tip: await tipOn(p),
                  coach: await p.evaluate(() => localStorage.getItem('bk_coach')) };
  ok('3 Skip tips closes the question', !after.veil);
  ok('4 and the coach is off, the open tip gone', after.coach === '0' && !after.tip,
     'bk_coach=' + after.coach + ' tip=' + after.tip);
  const s = await stayedSilent(p);
  ok('5 five more moments raise nothing: no tip, no confirm', s.shown === 0 && s.asked === 0,
     `tips ${s.shown}, confirms ${s.asked}`);
  ok('6 one tap on Coach off is one ask (one click sound)', sfx === 1, 'click sounds: ' + sfx);
  await p.context().close();
}

console.log('\nSTORAGE DEAD: THE PHONE THAT LOOPED');
{
  const p = await fresh(true);
  await raise(p);
  ok('7 a tip is up with storage dead', await tipOn(p));
  await tapSel(p, '#coachTip .ct-off');
  ok('8 Coach off asks the question', await veilOn(p));
  await tapSel(p, '#skipYes');
  ok('9 Skip tips closes the question and the tip', !(await veilOn(p)) && !(await tipOn(p)));
  const s = await stayedSilent(p);
  ok('10 the off holds for the session: five more moments, no tip, no confirm',
     s.shown === 0 && s.asked === 0, `tips ${s.shown}, confirms ${s.asked}`);
  await p.context().close();
}

console.log('\nTHE SWITCH STILL BRINGS HIM BACK');
{
  const p = await fresh(false);
  await raise(p);
  await tapSel(p, '#coachTip .ct-off');
  await tapSel(p, '#skipYes');
  await p.evaluate(() => document.getElementById('setCoach').click());
  await p.waitForTimeout(300);
  await raise(p);
  ok('11 Settings turns the coach back on and a tip shows again', await tipOn(p));
  await p.context().close();
}

console.log(`\n${fail ? 'FAILED ' + fail : 'ALL ' + pass + ' CHECKS PASS'}`);
await b.close();
process.exit(fail ? 1 : 0);
