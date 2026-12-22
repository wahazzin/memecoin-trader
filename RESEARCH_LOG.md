# RESEARCH LOG — memecoin-trader

## 2026-10-07 — Source study: Setuh (YouTube @setuhh), all 19 videos

Transcripts pulled with `crypto-ai-trader/tools/yt_learn.py` from the owner's PC (YouTube blocks
cloud servers). Full notes: project doc `claude/project3_setuh_research.md`.

**Verdict:** good teacher of how the trenches work; **not evidence**. No wallet, no trade log, every
example is a winner picked afterwards, referral links in every video, rules contradict across videos.
His own "realistic results" videos (~47 trades): ~77% win rate but average loss ≈ average win, and
the biggest loss (−5.2 SOL) beat the biggest win (+3.8). His edge is mostly **rug avoidance**.

**Candidate rules to test (hypotheses):** Pump.fun only; age ≤ 40 min, dev ≤ 5%, insiders ≤ 20%;
no holder > 4%; top holders not funded from the same place at the same time and not holding equal
SOL; no single dev-buy candle to ~10k; buy a 40–50% drop from a local high ≥ ~15k; stop −20%,
take profit +50–100%, exit after ~15 min with no volume.

## 2026-10-07 — Data probes (read-only, from GitHub's servers)

| Source | Works? | What it gives |
|---|---|---|
| PumpPortal websocket | ✅ new coins (~45,000/day) + migrations (~1/min) | Trade stream needs an API key funded with 0.02 SOL → **not needed**, see next row |
| **Solana public RPC `logsSubscribe` on the pump.fun program** | ✅ **free, no key** | **Every pump.fun trade** (~5.6M/day) decoded from TradeEvent: coin, buyer/seller wallet, SOL size, buy/sell, time, bonding-curve reserves (= exact price). ~11% of events decode as zero-size (to investigate in the recorder) |
| GeckoTerminal | ✅ | 1-minute OHLCV for migrated (PumpSwap) pools, 1,000 candles per call |
| DexScreener | ✅ | Token pairs incl. brand-new pump coins; "paid profile" feed |
| pump.fun frontend API | ❌ 404 | Not needed |

**Decision:** build our own recorder on the free trade stream. Recording forward (instead of buying
historical data) also removes survivorship bias and lookahead: we see every coin, including the
~99% that die, exactly as it looked at the time.

## 2026-10-07 — Recorder live + first measurements

**No paper-trading platform exists for pump.fun** (only browser extensions like DryFlip / GhostTrade for
manual clicking, which also simulate on live prices). Owner decision: we build our own. Paper fills will
use the live on-chain reserves at the moment of the order (pump.fun's price is a public formula), so a
paper fill = what the real market would have given at that instant. No invented slippage numbers:
delays and costs will be **measured** from our own recorded data (how fast prices move between seconds,
real fees from the events).

**Measured from the first hour of recording:**
- ~41,000 trades in 11 minutes (~5.4M/day), ~440 new coins per 11 min.
- **Real pump.fun fees, read from the trade events: 0.95% protocol + 0.30% creator = 1.25% per side,
  2.5% per round trip** before priority fees. Every scalp has to beat that.
- The free public Solana connection drops every 1–2 min and reconnects in ~2 s. Gaps are logged in
  every hour's `status` file, never hidden. If gaps turn out to matter, a free Helius key is the fix.
- Bug found and fixed: hour files flip-flopped at the hour boundary because of late trades and
  overwrote each other. Fixed (forward-only roll, unique file names), recorder restarted.

**Gemini "watch" tool works** (`tools/watch.py`, action `watch`): Gemini watches the actual video.
First test (Setuh, ponzi video) caught on-screen facts the transcript can't: 5-second chart, every Axiom
safety filter left off, 4.22 SOL balance, no trade history shown.

## 2026-10-07 — Paper trading goes through Jupiter (a real trading API), not our own math

Owner requirement: paper trades must come from a real platform, nothing assumed or modelled.
Searched for a memecoin trading platform with an API + paper mode. Found: browser-only paper tools
(PaperApe, MockApe, Meme Paper, Target, Aped) with **no bot API**; exchange testnets (Binance, Bybit,
Hyperliquid) that don't list fresh memecoins. None fits.

**Jupiter** (the swap router behind Axiom/Photon/Phantom swaps) has a free **quote API**: "swap X SOL
into this coin right now → you get exactly Y tokens", routed through the real pools, including
pump.fun's own fees and price impact. Probe 3 (2026-10-07 20:01 UTC, read-only):

- ✅ quotes for **brand-new pump.fun coins (~6 min old)**, routed via "Pump.fun"; and for migrated coins
  via "Pump.fun Amm".
- Buying 0.1 SOL and selling straight back = **−3.1% round trip** on most coins (fees + impact), up to
  −8% on thinly routed ones. Two coins had no sell route at that moment (a real-world risk too).
- Rate: ~18 successful quotes/second from one runner, plenty.

**Decision:** every paper buy and sell = a live Jupiter quote at that exact moment for that exact size;
the paper fill is the quote's output amount. The one thing no paper trading can show (Alpaca's
included): whether a real order would have landed before competing bots. That stays stated, not modelled.

## 2026-10-07 — Costs measured from real transactions; bonding-curve formula verified exactly

**Costs** (`research/measure_costs.py`, 178 real trades split into every SOL paid): pump.fun + creator fee
1.25% per side on standard coins; creator fee is 1–3% on ~2% of coins; priority fee median 0.00005 SOL
(p90 0.0015–0.003); new-account rent ~0.002 SOL on 60–90% of first buys; ~1% "unexplained" on terminal
users (terminal fees). All-in: ~4.5–5% round trip on 0.1 SOL, ~3% on 0.5 SOL. Details in COST_FACTORS.md.

**Formula check** (`research/check_formula.py`, verdict rule fixed before running: median ≤ 0.1%, worst
≤ 0.5%): our bonding-curve formula vs live Jupiter quotes on 43 coin/size pairs with unchanged reserves:
**0.0000% difference, buy and sell, at 0.1 / 0.5 / 2 SOL. PASS.** Backtests on recorded data can price
fills with the formula and get exactly what Jupiter would have quoted at that moment. (Coins that
graduated to PumpSwap use a different pool; they need their own check before being backtested.)

## 2026-10-08 — Live paper bot v0.1 switched on (after 4 smoke tests)

Spec: BOT_SPEC.md. Arms `m1_pass` (all Setuh checks pass at the M1 checkpoint) vs `m1_random` (random 10%
of all checkpoint coins). Fills: live Jupiter quotes (worse of two, 2 s apart) + measured costs; sells
that Jupiter can't route are priced from the coin's on-chain curve (marked). Circuit breaker 15%/day/arm.
Smoke tests found and fixed 3 bugs (see BOT_SPEC.md). Key observation: at the checkpoint, prices swing
±50% within 2 seconds, so stops fill far below −20% on dumps. Results only count after 6+ weeks.

## 2026-10-08 — Gemini watched 17 of 19 Setuh videos; M2 pre-registered

**What the screen adds** (Gemini notes, synthesized; Gemini itself made arithmetic errors, so any number
used gets checked against the frame first): his own wallet or full trade history is **never** shown;
P&L proof is cropped promo cards with referral links; on-screen realized losses −36%, −52%, −74% despite
a "−20% stop"; on-screen bet sizes 50–100% of the account (he says 10–25%); filter values change between
videos and even between screen and his own Discord card. **No live trade is provably a 40–50% dip entry**:
that rule rests on hindsight charts only.

**M2** (`research/M2_PREREG.md`): 40–50% dip from a local high ≥ 5× launch, first buy back in the band,
+100% / −20% (filled at the next real trade) / 15 min / 60 min, vs a random-entry control on the same coins.
Code validated on synthetic data: planted effect → PASS; no effect → NO EVIDENCE. Lesson from the
synthetic null: dip entries "beat random" even with no edge (random includes buying tops), so the
absolute after-cost expectancy criterion is essential.

## 2026-10-08 — First night of the paper bot + M1b data collection started

Overnight (~10 h, NOT evidence): `m1_pass` 79 closed trades, 23% wins, expectancy −0.075 SOL/trade;
`m1_random` 37 trades, 11% wins, −0.161 SOL/trade. Both arms hit the 15%/day circuit breaker (4 times in
total). 53 sells had to be priced from the on-chain curve because Jupiter had no route.

Started recording **who funded each checkpoint coin's top 10 holders** (wallet age, transaction count,
first funder, funding time) into `funding.jsonl`, for a later pre-registered test M1b. Recorded only, not
used for trading. Weekly report snapshots now saved every Monday in `weekly/` on `paper-state`.
Fixed: the backup cron could start a second recorder in parallel; now it only starts one when none runs.

## 2026-10-08 — Owner: "are you sure there's nothing to add?" → found 3 real gaps (read pump.fun's official docs)

Read all of pump.fun's public docs + IDLs and checked the open questions on live data (`research/probe_full.py`):
- **Graduated coins were invisible**: after migration they trade on PumpSwap (a different program). Now recorded,
  followed by the bot, and used by M1/M2 (amendment A2). PumpSwap pool reserves in events are BEFORE the trade
  (13,306 of 13,306 consecutive pairs).
- **Non-SOL coins (~1% of trades) had price 0** → could pass the live bot's checkpoint test (bug). Now excluded.
- **Fees after graduation vary 0.30–1.25% by market cap** (COST_FACTORS #19). Buyback is part of the 0.95%, not extra (#21).
Also: holder-reward and cashback coins exist (cost unchanged / rebate, conservative = ignore rebate).

## 2026-10-08 — Storage plan (tripwire + what to do), written before it's needed

The recorder adds ~250 MB/day to GitHub Releases (~7.5 GB/month). No published hard cap, but large repos can be
flagged. **Tripwire:** the hourly health check alerts on Discord at **15 GB** (≈ early December 2026).
**Plan when it fires (not before M1/M2 have run):** keep forever the 1-minute candles, creates, events and the
full tick data of coins that reached the M1 checkpoint or M2's 5× qualification (what any test uses); compact
the rest (ticks of coins that never got anywhere, ~90% of rows) into a yearly archive or delete it.
Decided with the owner's rule: every limit gets an early-warning alarm, not a failure alarm.

## 2026-10-12 — Weekly review (W42): duplicate recorders fixed; storage much faster than planned

**Bug (fixed): two recorders ran side by side most of the week.** The guard counted "in-progress runs incl.
this one" and expected its own run to be listed; often it was not yet, so the hourly backup cron started a second
recorder next to a running one (e.g. 2026-10-11 01:13 next to the 22:38 run), and both chains kept handing over
to successors. Data was uploaded twice for hours each day (duplicates are removed by signature at analysis, so
M1/M2 are not biased, but storage doubled). The guard now counts only OTHER runs (in progress + queued): cron
starts one only if none runs, a dispatched successor only if at most its predecessor runs, so an extra chain
dies out by itself.

**Storage is ~3-6x the plan.** Releases: 1.06 / 1.73 / 1.41 / 1.18 GB per day (10-08..10-11), ~5.9 GB total by
10-12 07:00 UTC. A single recorder alone writes ~30-45 MB/hour (~0.8-1 GB/day), not the planned ~250 MB/day.
At that rate the 15 GB tripwire fires around 2026-10-21/23, right when M1/M2 are due — the plan said "compact
not before M1/M2 have run". Question raised to the owner in the weekly review; nothing deleted.

**Diagnostics added:** paper-bot GAP events now record which stream (pump / amm) and how long the websocket had
been connected (~1,000 ConnectionClosed GAPs/day, cause unknown). Helius fallback: `helius_ok` stayed 0 all
week while `failed` RPC calls were ~15-20%, so the Helius key is most likely not set for the paper bot
(question for the owner; credits used: 0 of 1M).

## 2026-10-13: weekly paper top-up (BOT_SPEC amendment B1)

Both arms ~−70% after 6 days (243 closed trades, expectancy −0.10 SOL/trade m1_pass vs −0.13 m1_random).
The losses come mostly from costs (fill delay median 6%, fees ~2.5% round trip) and from stops filling far
below −20% (median −44%). With a shrinking bankroll the circuit breaker trips after a few stops, which
starves the test of trades. Owner approved refilling paper cash to 20 SOL each ISO week, identical for
both arms, logged and removed from drawdown in the report. No entry/exit/cost rule changed.

## 2026-10-13: W1 pre-registered — do top wallets stay good, and can we copy them?

Owner idea: watch hundreds of memecoin wallets and see whether copying the good ones works. The recorder
already stores the wallet on every trade, so no new data collection is needed. Rules fixed in
`research/W1_PREREG.md` BEFORE any wallet was ranked: top 50 wallets by design-period P&L, judged on a later
holdout (W1a skill vs luck), then a copy test buying/selling 2 s after them at real reserves with all costs,
vs copying random wallets (W1b). Code `research/w1.py` validated on synthetic data: planted persistent,
copyable skill → W1a PASS + W1b PASS; no skill → NO EVIDENCE on both (also a unit test). Runs with M1/M2
once 14 full days exist (~2026-10-21), research workflow action `w1`.

## 2026-10-26 — weekly review fixes (infrastructure/reporting only; no rule, arm or threshold changed)

- **Reconnect storm.** Paper-bot stream GAPs grew from ~1,300/day (W42) to 2,500–6,300/day (10-19 … 10-25):
  43,221 in total. About a third of the latest ones are `InvalidStatusCode` (the public RPC refused the websocket
  handshake, HTTP 413 in the recorder's logs; PumpPortal HTTP 502), and both the paper bot and the recorder
  retried every 2–3 s regardless. Now a connection that fails at once backs off 2 → 4 → … → 30 s; a connection
  that had been working still reconnects after 2 s (no extra data lost). GAP events now carry the HTTP status.
  `memebot/rpc.py` (Backoff, status_code), bot.py, recorder.py. Tests: test_paper_bot.py.
- **PumpPortal outages (upstream, not a bug):** 2026-10-16 ~12–15 UTC and 2026-10-25 ~11:40–15 UTC every
  connection was refused (HTTP 502) — the bot had 0 signals and the recorder recorded 0 new coins in those hours.
  Coins born then are absent from the data (excluded by the M1/M2/W1 rules anyway).
- **REPORT.md "Max drawdown -213.6%".** It was a percentage of the top-up-free equity, which goes below zero once
  losses exceed the 20 SOL start, and weekly files always showed the all-time figure. Now in SOL, inside the
  report window. `memebot/report.py`; test added.
- **M1/M2/W1 due (14 full days reached 2026-10-21 20:45 UTC) but NOT run** — see reviews/2026-W44.md: (1) the
  recorder logs a gap on every reconnect (hundreds per hour on most runners), and the pre-registered exclusion
  ("life overlaps a recorder gap") as coded (`created-60 … created+6000` s) would drop almost every coin; (2) the
  ~15.6 GB of recordings would not fit the runner's disk/RAM with the current all-in-memory loader. Running now
  would most likely spend the one-time holdout on a data artifact. Question to Yassin; nothing pre-registered
  was changed and no outcome was looked at.

## 2026-11-02 — Weekly review (W45): storage warning repeated every 6 h (alerting only)

The health check's 15 GB storage warning fired on 2026-10-27 and, like an outage alert, was re-sent every 6 hours
(~17 identical Discord pings by 11-02), each telling Yassin to "ask Claude to run the storage plan" — which
contradicts the plan itself (compact only after M1/M2/W1 have run on the raw data). Storage is not urgent (GitHub
publishes no total cap for release files; nothing is lost while it grows). The storage reminder now repeats once a
week and says there is nothing to do yet; outage alerts still repeat every 6 h. Releases total 16.7 GB on 11-02
(~0.25–0.6 GB/day). memebot/health.py only; test tests/test_health_alerts.py. No rule, arm or threshold changed.

## 2026-11-09 — Weekly review (W46): two infrastructure fixes (alerting + recorder upload; no rule, arm or threshold changed)

1. **False "couldn't read the bot's signals" alert every 6 h since ~2026-11-04 22:00 UTC** (~12 pings). Cause:
   raw.githubusercontent.com now answers suffix byte ranges (`Range: bytes=-4000`) with 501 "Unsupported client
   range"; the decoder (coins-judged) check was blind meanwhile (the bot judged coins in all 168 hours of the week, so
   nothing was missed). Fix: `memebot/health.py` `tail_text()` asks for the file length (HEAD, no gzip) and then an
   explicit range `bytes=START-` of the last 20 KB (one signal line can be ~0.8 KB). Test: tests/test_health_tail.py.
2. **One failed upload killed the recorder → hours 15–17 UTC of 2026-11-05 lost.** `gh release upload` got an HTTP 404
   from uploads.github.com at 16:02; because Actions runs the step with `bash -e` and `upload` was the last command of an
   `&&` list, the whole step exited and the recorder was killed (next start: cron at 18:57). Fix in recorder.yml: a
   failed upload keeps the hour folder and retries it on the next 5-min pass (final uploads retried 3×); double uploads
   are harmless (duplicates removed by transaction signature at analysis time). Test: tests/test_recorder_upload.py
   (fails on the old workflow).

## 2026-11-23 — Amendment B2: exits from the price paid (approved by Yassin)

See BOT_SPEC.md "Amendment B2". Up to 2026-11-16, 21% of take-profit exits lost money because +50%/−20% were
measured from the stream price at entry rather than the 2 s-delayed price actually paid. Now measured from
`paid_price` for both arms. Comparison clock restarts 2026-11-24 00:00 UTC (6-week minimum → ≈ 2027-01-05);
pre-B2 trades reported separately. Test: test_exit_rules_use_paid_price_b2.

## 2026-11-23 — M1/M2/W1: amendment B-data (option b, approved by Yassin), then each test run once

See the "Amendment B-data" section at the bottom of research/M1_PREREG.md, M2_PREREG.md, W1_PREREG.md. Gaps measured
from the data (> 30 s without any curve trade), day-by-day loader (research/stream.py), NaN → None fix in the loader,
data window 2026-10-07 20:45 → 2026-11-22. Validated: tests/test_stream.py (streamed W1 = old W1 exactly on
synthetic data; outage rule; missing values). Data-quality finding: November recordings have many holes, incl.
~5.4 h with almost no curve trades on 2026-11-20 10:37–16:00 UTC and ~6 h on 2026-11-05, which the health check
did not catch (it only checks that uploads happen, not what is in them).

## 2026-11-23 — New-coin feed: PumpPortal sees only ~1 in 4 new coins; on-chain creates added

`research/probe_create` (180 s live): 48 new coins from pump.fun's on-chain CreateEvent vs 12 from PumpPortal (11 in
both, creator + symbol agree 11/11). PumpPortal was the only create source for recorder and paper bot, so both have
been seeing only a fraction of new coins (likely part of the "activity drop" since October), and nothing while
PumpPortal was down (2026-11-20 10:37–16:00 UTC: hourly files with no coins/trades, no alert). Fix: decode CreateEvent
from the RPC log stream (memebot/decode.create), used by recorder and bot alongside PumpPortal (first source wins;
recorder stats `creates_chain` / `creates_pumpportal`). New health alert for near-empty recorder files. M1/M2/W1 data
window (to 2026-11-22) is unaffected: it uses what was recorded. Paper bot: covered by B2's restart (2026-11-24).

## 2026-11-23 — M1 / M2 / W1 verdicts (each run once on its holdout, amendment B-data)

Data: coins created 2026-10-07 20:45 → 2026-11-22; ~51% of coins excluded by the >30 s outage rule (1,060 curve
outages, 54 h of holes in total). Full tables: research/results/*_2026-11-23.md (also branch research-out).
M1's first run crashed on a code bug (UnboundLocalError in m1.outcomes when no trade follows the fill for 15 min)
before printing anything; fixed (prev = fill state) and run again with identical settings.

- **M1 (Setuh's scam checks): NO EVIDENCE — the checks point the wrong way.** PASS coins died MORE often than FAIL
  coins (design 62.6% vs 59.0%, holdout 66.7% vs 60.2%) and the mechanical trade on PASS coins did worse than on all
  coins (holdout −21.1% vs −15.4% per trade, t −5.7). Only C2 (dev holds ≤ 5%) is associated with fewer deaths
  alone (59.6% vs 64.6%). Matches the paper bot (m1_pass slightly worse than m1_random for 6 weeks).
- **M2 (buy the 40–50% dip): NO EVIDENCE.** The dip entry beats a random entry (holdout +8.1 pp, t 3.3) but still
  loses heavily: −22.7% per trade after costs in the holdout (n 446). "Less bad than random" ≠ profitable.
- **W1a (do top wallets stay good?): PASS.** The design-period top 50 wallets made +0.44 SOL per closed position in
  the holdout (95% CI +0.28 … +0.63), far above other eligible wallets (−0.04); Spearman +0.44. Skill (or insider
  access) persists.
- **W1b (can we copy them?): NO EVIDENCE.** Copying them 2 s late at real reserves loses −14.9% per trade after costs
  (n 23,406, t −34), although it beats copying random wallets by +6.8 pp. Per W1_PREREG §6: skill exists but can't
  be copied at our speed and costs; their timing may be studied as a feature in a later pre-registered test.
Caveats: November data has many holes and PumpPortal (the create source until today) delivered only ~1 in 4 new
coins, so the recorded population may not be all coins. None of these verdicts can be re-run with other settings.

## 2026-11-23 — Paper bot: quiet-feed alert (review W48 question 6, approved via "fix everything")

The bot now sends one Discord alert if it judges no coin for 2 h, and one when coins flow again (memebot/bot.py
`check_quiet`, test added). Alerting only. Together with the on-chain create feed and the recorder content alert,
a repeat of the 2026-11-20 outage would now be caught within ~2 h and mostly not happen at all.

## 2026-11-24 — Helius fallback finally configured

Why the fallback was never used (0 Helius calls every week while ~7% of public-RPC calls failed): the secret had been
saved as `HELIOS_API_KEY` (typo); the code reads `HELIUS_API_KEY`. Yassin added `HELIUS_API_KEY` today. The paper bot
picks it up at its next run (secrets are read when a run starts); `rpc.helius_ok` in equity.jsonl should go above 0.
Budget: fallback only on failed public calls (~4.5k/week) vs 1M free credits/month.

## 2026-12-22: paper bot results lost 2026-12-06 → 12-22 (state file over GitHub's 100 MB limit) — fixed

**What happened:** `funding.jsonl` (top-holder funding data for the future M1b test) reached 100.01 MB on
2026-12-06 04:19 UTC. GitHub refuses files over 100 MB, so every save of the paper-state branch was rejected.
The bot kept running, but each 5-hour run restarted from the 2026-12-06 state, so ~16 days of paper trades
were never kept. They can't be recovered. The health check did alert (paper state not saved), but nobody acted
on it, and the weekly review had stopped (see below).

**Fix:** `memebot/rotate.py`: before every save, any log over 40 MB is gzipped into `archive/<name>/` and
emptied (nothing deleted). The report reads the archives too, so totals since the start are kept. If a file is
still over 95 MB the bot posts to Discord. The hourly health check now also warns when any paper-state file
passes 80 MB. Test added (`tests/test_rotate.py`).

**Also found today:** the weekly review scheduled task has failed since 2026-11-30 because it can't attach the
crypto-ai-trader repo (GitHub blocked it on 2026-11-26), and it was suspended. No weekly reviews since W48.

## 2026-12-23: moving the 24/7 recorder + paper bot off GitHub Actions (owner chose option B)

GitHub's support page confirmed the likely reason crypto-ai-trader was disabled: "using GitHub Actions as a
continuously running service", i.e. self-restarting 24/7 workflows. This repo did the same (recorder + paper bot)
and also stores 42.8 GB of recorder data in Releases. Owner chose to keep the bot running but move it: free Oracle
Cloud VM, set up by `deploy/setup.sh` (systemd services, 5-min save to `paper-state`, 30-min code updates,
`status/host.json` heartbeat; health check reads it). No rule, arm, threshold or cost changed: same code, same
fills, same state. After the server runs, `recorder.yml`/`paperbot.yml` get disabled; then the Release data gets
compacted per the 2026-10-08 storage plan (tests that used it ran on 2026-11-23).
