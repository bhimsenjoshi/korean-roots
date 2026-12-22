# Korean progress — Bhim

**Started:** 2026-10-04 · **Syllabus:** 12 weeks (see `korean-tutor` skill) — pace adjusted, see placement
**Current unit:** 8 — Requests at work (-(으)세요, -아·어 주세요, 부탁드립니다); honorifics (10) running in parallel
**Study time:** ~21:00 IST daily · weekly report Sunday 20:00
**Root log:** `roots.md` (+ `roots/posters/*.png`, rendered by `poster.py` from `roots.json`) — started 2026-12-22 with 入/產/動

## Placement (2026-10-04)
He reports **TOPIK I 2급**. Verified by production, not by certificate:
- Owned: greetings/self-intro, 이/가, 을/를, past -았/었어요 (어제 친구가 왔어요 ✓), 주세요 requests (이메일을 보내 주세요 ✓).
- Gap: ㅂ니다 conjugation on vowel stems (기다리습니다 ✗ → 기다립니다), title address (부장님 unknown to him).
- Consequence: units 1–7 not re-taught; start at 8, honorifics (10) next. Unit-1 greeting queue still owed (12 cards).

## Cards
- Seeded day 1: 20 cards, all unit 1, all due.
- Added session 1: ids 21–23 (회사/팀/개발, unit 1); ids 24–27 (부장님/팀장님/사장님 unit 10, 확인 부탁드립니다 unit 8).
- Added session 2: ids 28–30 (회의/자료/일정, unit 8).
- Added session 3: ids 31–33 (기다리다/시작하다/끝나다, unit 8 — the ㅂ니다 intake drill).
- Added session 4: ids 34–36 (보고서/드리다/말씀, unit 10 — honorific intake). 36 cards, 33 due.
- Added 12-13 late session: ids 40–42 (동료 unit 1, 어제 잘 쉬셨어요? unit 1, 회장 unit 2).
- Added session 9 (12-14): ids 43–45 (퇴근/결재/부서, unit 8). 45 cards.
- **Week 1 closed (10-11): still nothing graded** — all 36 cards have never been graded once and are
  now 7 days overdue.
- **Week 2 closed (10-18): no change at all** — 0 cards added, 0 graded, 0 mistakes logged. Same 36
  cards, all due, 13 days overdue. Reviews still 4 (all 10-04 22:24).

## Patterns he owns
- Past tense -았/었어요 (왔어요).
- Particles 이/가, 을/를 (incl. 받침 distinction: 물을).
- Requests with -아/어 주세요 (보내 주세요) — his spacing 보내주세요 noted, not yet corrected to standard.
- Polite formal register: he reaches for -습니다/-ㅂ니다 by default (right instinct, sloppy attachment).

## Recurring mistakes
- **ㅁ/ㅂ slip**: 볼을 → 물을 (meaning-changing: 물 water / 불 fire). He called it a typo; still watched.
- **ㅂ니다 attachment**: 기다리습니다 ✗ → 기다립니다 (vowel stem + ㅂ니다, 받침 stem + 습니다). He also uses ㅂ니다 where a request form (-아/어 주세요) is needed.
- **Titles**: 부장님 unknown; he asked "부장님 뭐예요?" instead of producing a request. Unit-10 target.

## Status
**PAUSED 2026-12-22 09:42 IST** at his request — "stop this con job for now, I am not doing anything
with that yet". Both crons paused (daily `07101914aa76`, weekly `c6e024fe1a37`); no scheduled messages.
Note: daily openers went out 12-14 → 12-21 nightly with no reply — that pile is what he asked to stop.
State: 45 cards, 45 due, reviews 3 + 3 graded (ids 1–3, all 12-13, due 12-14), 10 mistakes. Fresh start
on 12-13 got as far as 3 of 8 greeting items (id 1 안녕하세요 was also answered back on 10-04).

## Next session plan
- **Lead with ids 4–8**, one card at a time, grade honestly. New material only after those are graded.
- Correction budget: two errors per message max, ❌/✅ on one line.
- ㅂ니다 vs 습니다 attachment taught live again today — keep it as the running grammar point until he
  produces it unprompted; pair with -(으)시- → 하십니다 (unit 10).
- Numbers (세 시 / 오백 원 / 두 명) folded into a question about his day, not a drill line.
- Slot question asked once per week at most: 21:00 IST, or a morning/commute slot.

## Log
- **2026-10-04** — profile `korean` built: SRS store seeded, tutor persona set, Telegram bot
  @BhimsKoreanBot wired, daily + Sunday crons created. First session pending.
- **2026-10-04 (21:00)** — session 1 opened: greeting + queue summary (20 due) + grammar point
  저는 …입니다 + added 회사/팀/개발 (ids 21–23, unit 1). First quiz card served: id 1 안녕하세요 (EN→KO).
- **2026-10-04** — placement turn: claims TOPIK 2급; produced particles/past correctly, missed 부장님
  and ㅂ니다 attachment. Unit set to 8. Cards 24–27 added. One journal entry mislabeled:
  "부장님 뭐예요?" logged as a grammar gap when it was a vocabulary gap — bear that in mind when
  reading `journal` weak-tag stats.
- **2026-10-04 (22:34)** — built day-wise progress: `daylog.py` (progress-log.md from korean.db +
  `daily/*.md`), `dashboard.py` (static progress.html + live server on 127.0.0.1:8787, verified HTTP 200),
  and `daily/2026-10-04.md`. Server pid changed on restart — find it with `ss -ltnp | grep 8787`.
  Session notes must be written to `daily/` each session or the log shows blank days.
- **2026-10-05 (session 2 opener, cron)** — 30 cards due (27 owed + 3 new). Added ids 28–30
  회의 / 자료 / 일정 (unit 8, vocab); 일정 targeted at his 일장 spelling slip. Opened with
  -ㅂ니다/-습니다 attachment as today's grammar point; first quiz card id 1 안녕하세요 (EN→KO).
- **2026-10-04 (23:05)** — wrote the driving script he asked for:
  `driving/korean-driving-drills-w1.txt` — 48 items in 5 blocks (phone/greetings · requests · ㅂ니다+past ·
  numbers · questions/titles), Gemini run-instructions, a 5-drive rotation, twist rules, and appendices
  (twists, the two endings, his own past corrections). Korean double-checked; the 수고하셨습니다 point was
  verified against native sources (it's “praise downward” → use 먼저 들어가겠습니다 / 내일 뵙겠습니다 with a 부장님).
- **2026-10-06 (session 3 opener, cron)** — 30 cards due (all unit 1 / ungraded), 2 days overdue.
  Added ids 31–33 기다리다 / 시작하다 / 끝나다 (unit 8, vowel-stem ㅂ니다 drill). Today's grammar:
  ㅂ니다 vs 습니다 attachment (vowel stem + ㅂ니다, 받침 stem + 습니다). First quiz card: id 1
  안녕하세요 (EN→KO). If he does not answer today, ask whether 21:00 IST still suits — three openers
  in a row with zero grades means the loop, not the material, is the problem.
- **2026-10-07 (session 4 opener, cron)** — 33 cards due, 3 days overdue, still zero grades (confirmed
  against session history: last Telegram activity 2026-10-05 08:17 IST). Added ids 34–36
  보고서 / 드리다 / 말씀 (unit 10). Today's grammar: -(으)시- + title address, replacing the ㅂ니다
  point (sent twice, no reply). Served id 27 확인 부탁드립니다 as the first question instead of the
  trivial id 1, and asked whether a morning slot fits better than 21:00 IST. Wrote
  `daily/2026-10-07.md`.
- **2026-10-08 (session 5 opener, cron)** — 36 cards due, 4 days overdue, still zero grades (DB confirms
  no review since 2026-10-04 22:24). **No new cards added** — held the 3 words instead of adding a fifth
  day of unread material. Grammar point reverted to -습니다/-ㅂ니다 attachment (vowel stem 기다립니다 vs
  받침 stem 먹습니다); the 10-07 honorific point was never answered, so "moving on" was premature.
  Served id 1 안녕하세요 (EN→KO) on purpose — easiest card, because after four unanswered openers the
  blocker is friction, not difficulty. Asked once more about the 21:00 slot. Wrote `daily/2026-10-08.md`.
- **2026-10-09** — no cron opener and no daily note in the record; treat as a gap day, not a study day.
- **2026-10-10 (session 6 opener, cron, 00:10 IST)** — 36 cards due, 6 days overdue, still zero grades.
  **No new cards** (fifth held session). Grammar point repeated: -습니다/-ㅂ니다 attachment (기다립니다
  vs 먹습니다). Served id 1 안녕하세요 (EN→KO) and phrased the greeting so it didn't give the answer
  away. Asked whether 21:00 IST still works or a morning/commute slot fits better. Wrote
  `daily/2026-10-10.md`. If a seventh opener goes unanswered, stop opening with a queue summary —
  send a single one-line question instead; the format is not reaching him.
- **2026-10-10 (session 7 opener, cron, 21:00 IST)** — 36 cards due, 6 days overdue, still zero grades
  (reviews 4, last 2026-10-04 22:24; session history confirms six unanswered openers). **Format
  changed**: dropped the queue summary + grammar lecture to a 4-line message — one question, one
  status half-line, one slot offer. No grammar point sent (ㅂ니다 attachment had gone out three times
  unanswered) and **no new cards** (sixth held session). Served **오늘 회의가 몇 시에 있었어요?**
  instead of a fifth serving of id 1; it drills numbers + 에 for time + past tense on his real day.
  If session 8 is also silent, stop the daily opener and keep only the Sunday report. Wrote the
  session-7 section in `daily/2026-10-10.md`; regenerated `progress-log.md` + `progress.html`.
- **2026-10-11 (Sunday report, cron, 20:00 IST) — week 1 closed.** 36 cards created, **0 graded**;
  reviews 4 (all 10-04 22:24), retention 100% on n=4 — statistically empty. 8 mistakes logged
  (spelling ×5, grammar ×2, particle ×1). Report sent under 10 lines: count, retention + its sample
  size, the top-3 corrections (ㅂ니다 attachment · 주세요 spacing · ㅁ/ㅂ·vowel slips), unit 8/10, the
  one fix for week 2 (**grade 10 of the 36** — loop, not material), and the 21:00 IST slot question.
  Wrote `daily/2026-10-11.md`; regenerated `progress-log.md` + `progress.html`.
- **2026-10-12 (cron, 21:00 IST) — pause held, nothing sent.** Daily job fired as scheduled; no message
  sent on purpose. Verified before deciding: 0 new reviews, 0 new mistakes (last 2026-10-04 22:24),
  no inbound Telegram update since 2026-10-05 08:15 (`logs/gateway.log` + `telegram_update_receipts`),
  36 cards / 36 due, 8-day-old queue. Yesterday's message told him it was the last daily opener, so
  sending a 9th today would contradict it. Daily openers stay paused; Sunday 20:00 report is the only
  scheduled message until he replies or names a different slot. No cards added, no daily note written
  (gap day, like 10-09). Cron prompt asks for an opener — overridden by this pause; lift it on his
  first reply.
- **2026-10-13 (cron, ~22:15 IST) — pause held, nothing sent.** Pre-flight check only: 36 cards / 36
  due (9 days overdue), reviews still 4 (all 10-04 22:24), mistakes still 8 (last 10-04), no inbound
  Telegram since 2026-10-05 08:15 (`gateway.log` shows only healthy polling + a cold-boot drop of
  queued updates). Pause from 10-11 stands: no daily opener, Sunday 20:00 report is the only scheduled
  message until he replies or names a slot. No cards added, no daily note (gap day, like 10-09/10-12),
  no grammar point re-sent. If 10-18 stays silent too, the Sunday report should offer a hard reset
  (drop to ~10 cards, or restart at unit 1) instead of repeating the 21:00 slot question a third time.
- **2026-10-14 (cron, 21:00 IST) — pause held, nothing sent.** Pre-flight only: 36 cards / 36 due
  (10 days overdue), reviews still 4 (all 2026-10-04 22:24), mistakes still 8 (last 10-04), latest
  inbound Telegram update still 2026-10-05 08:15 IST (`telegram_update_receipts_8657234887.json`,
  max update ts 1791168318 = 10-05 08:15; gateway.log shows only healthy polling/transport retries).
  Pause from 10-11 stands — a 10th opener would contradict "this was the last one", and the last two
  daily slots (10-12, 10-13) were held the same way. No cards added (eighth held session), no grammar
  point re-sent, no daily note (gap day, like 10-09/10-12/10-13). Sunday 10-18 20:00 report remains the
  only scheduled message, and should lead with the hard reset (drop to ~10 cards, or restart at unit 1)
  rather than a third repeat of the 21:00 slot question.
- **2026-10-15 (cron, 21:00 IST) — pause held, nothing sent.** Pre-flight only: 36 cards / 36 due
  (11 days overdue), reviews still 4 (cards 5/11/14/27, all 2026-10-04 22:24 or earlier), mistakes
  still 8 (last 2026-10-04), latest inbound Telegram update still `534893852` = 2026-10-05 08:15 IST
  (receipts file unchanged; no newer message receipts; gateway.log shows only healthy polling plus
  transport retries at 15:24 and 20:59). Pause from 10-11 stands — a 10th opener would contradict
  "this was the last one", and 10-12/10-13/10-14 were held identically. No cards added (ninth held
  session), no grammar point re-sent, no daily note (gap day, like 10-09/10-12/10-13/10-14). Sunday
  10-18 20:00 report is the only scheduled message and must lead with the hard reset (drop to ~10
  cards, or restart at unit 1) rather than a third repeat of the 21:00 slot question.
- **2026-10-16 & 2026-10-17 (cron) — pause held, nothing sent.** Pre-flight only, both days the
  same: 36 cards / 36 due (12 days overdue on 10-17), reviews still 4 (`stats` reviews_30d 4,
  retention 100% on n=4), mistakes still 8 (`journal` max ts 2026-10-04T22:24), no newer inbound
  Telegram receipt than 2026-10-05 08:15 (gateway.log shows only cold boots dropping queued updates
  and healthy polling). Pause from 10-11 stands through the weekend: an 11th/12th opener would
  contradict "this was the last one". No cards added (tenth/eleventh held session), no grammar point
  re-sent, no daily notes (gap days, like 10-09/10-12…10-15). **Sunday 10-18 20:00 report is the only
  scheduled message and must lead with the hard reset** (drop to ~10 cards, or restart at unit 1) —
  not a fourth repeat of the 21:00 slot question.
- **2026-10-11 (session 8 opener, cron, 21:00 IST) — last daily opener.** 36 cards due, 7 days overdue,
  still **zero grades** (reviews 4, all 10-04 22:24; no new mistakes since 10-04). Session history
  re-checked: the only non-cron session in this profile is `@session:korean/20261004_215601_1021147d`,
  last user activity 2026-10-05 08:17 IST → eight openers, zero replies. **No new cards** (seventh held
  session; the cron template's "3 new words" was dropped on purpose — a seventh day of unread material
  only worsens the pile). Message 4 lines: greeting · status (36 due, 0 graded, no new words, grammar
  only when he answers) · one question, id 1 안녕하세요 reframed for his real day (내일 아침 사무실에서
  동료를 만나면 뭐라고 해요?). The -습니다/-ㅂ니다 point is named, not re-taught — it went out unanswered
  on 10-06, 10-08 and 10-10. **Pause now active: no daily opener until he replies; the Sunday 20:00
  report is the only scheduled message.** Updated `progress.md`, appended the session-8 section to
  `daily/2026-10-11.md`, regenerated `progress-log.md` + `progress.html`.
- **2026-10-18 (Sunday report, cron, 20:00 IST) — week 2 closed.** Zero change since 10-11: 36 cards,
  36 due, **0 added, 0 graded** this week (reviews still 4, all 2026-10-04 22:24), mistakes still 8
  (last 10-04). No inbound Telegram since 2026-10-05 08:15. Report sent under 10 lines: 0 new / 0 graded,
  retention 100% on n=4 flagged as a meaningless sample, top-3 carried-over corrections (ㅂ니다
  attachment · verb+주세요 spacing · ㅗ/ㅜ + 일정 slips), unit 8 with 10 in parallel, and the one fix for
  week 3 — **hard reset: grade ids 1–10, not 36** (or restart at unit 1). Closing line asked whether
  21:00 IST still fits or a morning/commute slot would actually get done — phrased as a slot offer
  attached to the reset, not a fourth standalone nag. Pause from 10-11 still stands: no daily openers,
  Sunday report is the only scheduled message. No cards added (twelfth held session). Wrote
  `daily/2026-10-18.md`; regenerated `progress-log.md` + `progress.html`.
- **2026-10-18 (cron, 21:00 IST) — daily opener held, nothing sent.** The 21:00 job fired an hour
  after the Sunday report had already gone out (report note written 20:00, log entry above). A second
  message the same evening would repeat the reset offer and contradict the 10-11 "this was the last
  daily opener" commitment. Pre-flight confirmed no change: 36 cards / 36 due (14 days overdue),
  `reviews_30d` 4 (all 2026-10-04 22:24), mistakes still 8 (last 10-04 22:24), latest inbound
  Telegram update still `534893852` = 2026-10-05 08:15 IST (receipts file unchanged; gateway.log only
  transport retries). No cards added (thirteenth held session), no grammar re-sent, no new daily
  section (10-18 section already exists). Pause holds: next scheduled message is the 10-25 Sunday
  report, which should state the fork plainly — reply with any Korean at all and the queue is trimmed
  to ids 1–10; silence past 10-25 means the daily+Sunday crons are paused pending his word.
- **2026-10-19 (cron, 21:00 IST) — daily opener held, nothing sent.** Pre-flight only: 36 cards /
  36 due (15 days overdue), `stats` reviews_30d 4 (avg q 4.25, retention 100% on n=4), mistakes
    still 8 (max ts 2026-10-04T22:24), max_unit 10. Latest inbound Telegram update still `534893852`
    = 2026-10-05 08:15 IST (receipts file unchanged; gateway.log on 10-19 shows only a cold boot
    dropping queued updates + healthy polling at 10:08). The 10-18 20:00 report is 25 hours old and
    already carried the reset offer + slot question; a second consecutive message would repeat it.
    No cards added (fourteenth held session), no grammar re-sent, no daily note (gap day).
    **Next message: 10-25 Sunday report**, which states the fork — any Korean reply trims the queue to
    ids 1–10 and lifts the pause; continued silence means the daily opener cron gets paused too.
- **2026-12-13 (Sun, 22:38 IST) — he's back, pause lifted, fresh start.** Inbound 새로 ("anew") — first
  Telegram message since 2026-10-05 08:15, 55 days of silence. Live session resumed `korean-daily`, which
  fired this catch-up opener. Pre-flight: 39 cards (36 owed + 3 added today), 36 due, still 0 graded
  beyond the 4 reviews of 2026-10-04 22:24, mistakes still 8 (last 10-04), max_unit 10.
  **Opener trimmed to ids 1–8** (unit-1 greetings) — a 36-card dump is what killed the last loop.
  Grammar point: -ㅂ니다 vs -습니다 attachment (기다립니다 / 확인합니다 vs 먹습니다). Added ids 37–39
  부탁 / 확인하다 / 야근 (unit 8). First card served: id 1 안녕하세요, framed as "내일 아침 사무실에서
 동료를 만나면 뭐라고 해요?" so the answer isn't given away. Wrote `daily/2026-12-13.md`.
 - **2026-12-15 (opener, cron, 21:00 IST)** — 45 due, no grades since 12-13. Grammar point re-sent:
  -(으)시- honorific; first card id 4 반갑습니다; 3 new words held back (review first).
- **2026-12-16 (opener, cron, 21:00 IST)** — 45 due, still no grades since 12-13 (ids 1–3 only);
  12-14 and 12-15 openers unanswered. No cards added (45 already ungraded). Grammar point named:
  -(으)시- → 확인하십니다. First card **id 5 처음 뵙겠습니다** (meaning check) — id 4 had been served
  three days running, so the block moves on rather than looping. 3 new words parked until ids 4–8
  are graded; numbers drill still owed. Wrote `daily/2026-12-16.md`.
- **2026-12-17 (opener, cron, 21:00 IST)** — 45 due, still no grades since 12-13 (ids 1–3 only).
  Grammar point: -ㅂ니다/-습니다 attachment (기다립니다 vs 먹습니다, paired with -(으)시- →
  확인하십니다). First card **id 6 실례합니다** (meaning check; id 4 served 12-14/12-15, id 5 on 12-16).
  3 new words parked (45 ungraded). Wrote `daily/2026-12-17.md`; regenerated `progress-log.md` +
  `progress.html`.
- **2026-12-14 (session 9 opener, cron, 21:00 IST)** — he came back on 12-13 22:40 and graded ids
 1–3 (q4 each, interval 1 → due today), logged 회장/화장 as a vocab mistake, added ids 40–42 himself
 (동료, 어제 잘 쉬셨어요?, 회장). Today: 42 due. Added ids 43–45 퇴근 / 결재 / 부서 (unit 8, hanja
 notes). Grammar point named: -(으)시- → 확인하십니다 / 기다리십니다. First card served: id 4
 반갑습니다 (framed as "안녕하세요 다음에 뭐라고 해요?"). Wrote `daily/2026-12-14.md`; regenerated
 `progress-log.md` + `progress.html`.
 - **2026-12-18 (opener, cron, 21:00 IST)** — 45 due, still no grades since 12-13 (ids 1–3 only);
 12-14 … 12-17 openers unanswered. Grammar point: -(으)시- honorific (확인하다 → 확인하십니다).
 First card **id 7 잠시만요** (EN→KO production, meeting framing; ids 4/5/6 were served 12-14…12-17).
 3 new words parked (45 ungraded). Wrote `daily/2026-12-18.md`; regenerated `progress-log.md` +
 `progress.html`.
 - **2026-12-19 (opener, cron, 21:00 IST)** — 45 due, no grades since 12-13; 12-14 … 12-18 all unanswered.
 Grammar point: ㅂ니다/습니다 attachment again (기다립니다 / 먹습니다). First card **id 8 알겠습니다**
 (meaning check, 팀장님이 일을 맡겼을 때). 3 new words parked (사무실 / 서류 / 메일) — not added while
 the 45-card queue stays ungraded. Wrote `daily/2026-12-19.md`; regenerated `progress-log.md` + `progress.html`.
- **2026-12-20 (opener, cron, 21:00 IST)** — 45 due, still 0 grades since 12-13; no inbound Telegram since
  12-13 23:00 (receipts max ts 1797183034), so 12-14 … 12-19 all unanswered. Grammar point: -(으)시-
  (확인하다 → 확인하십니다). First card **id 9 네** served as production (팀장님이 「자료 확인했어요?」라고
  물을 때 긍정으로 한 문장) since a bare meaning check would be trivial. 3 new words parked (사무실 /
  서류 / 메일). Wrote `daily/2026-12-20.md`; regenerated `progress-log.md` + `progress.html`.
- **2026-12-21 (opener, cron, 21:00 IST)** — 45 due, still 0 grades since 12-13; 12-14 … 12-20 all
  unanswered (7 straight). Grammar point named in one clause only: -(으)시- (확인하다 → 확인하십니다).
  First card **id 10 아니요** — production, not meaning check: 부장님이 「자료 확인했어요?」라고 물었는데
  아직 못 했다 → one polite sentence (아니요, 아직입니다 / 아직 확인 못 했습니다). 3 new words parked
  (사무실 / 서류 / 메일). Wrote `daily/2026-12-21.md`; regenerated `progress-log.md` + `progress.html`.
  Sunday 12-27 report: state the fork (any Korean reply trims queue to ids 1–10 and lifts the pause;
  continued silence pauses the daily cron) — do not repeat the opener a ninth time.
- **2026-12-22 (09:42 IST) — he asked to stop; both crons paused (daily `07101914aa76`, weekly
  `c6e024fe1a37`).** His words: "stop this con job for now / I am not doing anything with that yet" —
  he had received eight unanswered nightly openers (12-14 → 12-21) after the 12-13 fresh start, which
  got answers on 12-13 only (ids 1–3 graded q4, ids 40–42 added, 동료/회장 hanja exchange). Paused via
  `cronjob_manage pause`, verified `state: paused` for both; no messages scheduled. No cards added, no
  grades, no final quiz — his last inbound before this was the 12-13 session. **Do not open again until
  he writes; on his next message, resume only what he asks for (no nightly opener by default).**
