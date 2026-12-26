# Paper bot check-in (2026-12-26 00:07 UTC)

> PAPER ONLY. Fills = live Jupiter quotes (worse of two, 2 s apart) + measured costs (COST_FACTORS.md).

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 1449 / 238 / 21 | 1447 | 22% | +0.2953 | -0.2068 | **-0.0951** | -137.5590 | 7.780 (top-ups 125.99) | -138.574 | 2 | 0 |
| `m1_random` | 1492 / 180 / 129 | 1491 | 24% | +0.2919 | -0.2085 | **-0.0907** | -135.1871 | 9.736 (top-ups 124.80) | -135.300 | 1 | 0 |

- Exit reasons: {'take_profit': 672, 'stop_loss': 1880, 'no_volume_15m': 385, 'max_hold_60m': 1}
- Sells priced by the verified curve formula because Jupiter had no route: 1438
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +3.643, m1_random +8.416
- Circuit breakers fired: 131
- Stream gaps logged: 136939

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.

## Since amendment B2 (2026-11-24 00:00 UTC, exits from the price paid) — the comparison that counts now

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 467 / 66 / 0 | 465 | 21% | +0.3430 | -0.1903 | **-0.0802** | -37.2873 | 7.780 (top-ups 125.99) | -39.396 | 2 | 0 |
| `m1_random` | 494 / 70 / 14 | 493 | 22% | +0.3801 | -0.1989 | **-0.0732** | -36.0933 | 9.736 (top-ups 124.80) | -35.776 | 1 | 0 |

- Exit reasons: {'stop_loss': 590, 'take_profit': 184, 'no_volume_15m': 184}
- Sells priced by the verified curve formula because Jupiter had no route: 598
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +0.757, m1_random +1.790
- Circuit breakers fired: 35
- Stream gaps logged: 32975

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.
