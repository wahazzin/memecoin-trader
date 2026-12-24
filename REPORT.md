# Paper bot check-in (2026-12-24 00:06 UTC)

> PAPER ONLY. Fills = live Jupiter quotes (worse of two, 2 s apart) + measured costs (COST_FACTORS.md).

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 1422 / 234 / 21 | 1421 | 22% | +0.2961 | -0.2072 | **-0.0942** | -133.8248 | 11.989 (top-ups 125.99) | -134.364 | 1 | 0 |
| `m1_random` | 1411 / 163 / 129 | 1409 | 23% | +0.2895 | -0.2098 | **-0.0925** | -130.3651 | 13.872 (top-ups 124.80) | -131.082 | 2 | 0 |

- Exit reasons: {'take_profit': 653, 'stop_loss': 1816, 'no_volume_15m': 360, 'max_hold_60m': 1}
- Sells priced by the verified curve formula because Jupiter had no route: 1364
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +3.641, m1_random +8.179
- Circuit breakers fired: 127
- Stream gaps logged: 134035

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.

## Since amendment B2 (2026-11-24 00:00 UTC, exits from the price paid) — the comparison that counts now

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 440 / 62 / 0 | 439 | 21% | +0.3475 | -0.1904 | **-0.0764** | -33.5532 | 11.989 (top-ups 125.99) | -35.187 | 1 | 0 |
| `m1_random` | 413 / 53 / 14 | 411 | 21% | +0.3910 | -0.2015 | **-0.0761** | -31.2713 | 13.872 (top-ups 124.80) | -31.558 | 2 | 0 |

- Exit reasons: {'stop_loss': 526, 'take_profit': 165, 'no_volume_15m': 159}
- Sells priced by the verified curve formula because Jupiter had no route: 524
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +0.755, m1_random +1.553
- Circuit breakers fired: 31
- Stream gaps logged: 30071

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.
