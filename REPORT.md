# Paper bot check-in (2026-12-04 01:37 UTC)

> PAPER ONLY. Fills = live Jupiter quotes (worse of two, 2 s apart) + measured costs (COST_FACTORS.md).

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 1311 / 219 / 21 | 1311 | 23% | +0.2885 | -0.2067 | **-0.0937** | -122.8765 | 8.400 (top-ups 111.78) | -123.753 | 0 | 0 |
| `m1_random` | 1333 / 152 / 125 | 1332 | 24% | +0.2876 | -0.2092 | **-0.0913** | -121.6286 | 10.263 (top-ups 110.33) | -121.526 | 1 | 0 |

- Exit reasons: {'take_profit': 624, 'stop_loss': 1690, 'no_volume_15m': 328, 'max_hold_60m': 1}
- Sells priced by the verified curve formula because Jupiter had no route: 1237
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +3.568, m1_random +7.726
- Circuit breakers fired: 118
- Stream gaps logged: 131479

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.

## Since amendment B2 (2026-11-24 00:00 UTC, exits from the price paid) — the comparison that counts now

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 329 / 47 / 0 | 329 | 22% | +0.3302 | -0.1825 | **-0.0687** | -22.6048 | 8.400 (top-ups 111.78) | -24.575 | 0 | 0 |
| `m1_random` | 335 / 42 / 10 | 334 | 22% | +0.4040 | -0.1970 | **-0.0675** | -22.5349 | 10.263 (top-ups 110.33) | -22.002 | 1 | 0 |

- Exit reasons: {'stop_loss': 400, 'take_profit': 136, 'no_volume_15m': 127}
- Sells priced by the verified curve formula because Jupiter had no route: 397
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +0.682, m1_random +1.099
- Circuit breakers fired: 22
- Stream gaps logged: 27515

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.
