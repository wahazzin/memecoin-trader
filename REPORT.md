# Paper bot check-in (2026-12-29 00:26 UTC)

> PAPER ONLY. Fills = live Jupiter quotes (worse of two, 2 s apart) + measured costs (COST_FACTORS.md).

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 1527 / 249 / 21 | 1521 | 22% | +0.2972 | -0.2072 | **-0.0944** | -143.6074 | 15.728 (top-ups 139.42) | -144.371 | 6 | 0 |
| `m1_random` | 1574 / 192 / 129 | 1574 | 23% | +0.2966 | -0.2076 | **-0.0900** | -141.7357 | 15.913 (top-ups 138.12) | -142.368 | 0 | 0 |

- Exit reasons: {'take_profit': 697, 'stop_loss': 1981, 'no_volume_15m': 416, 'max_hold_60m': 1}
- Sells priced by the verified curve formula because Jupiter had no route: 1550
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +3.643, m1_random +8.491
- Circuit breakers fired: 136
- Stream gaps logged: 148305

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.

## Since amendment B2 (2026-11-24 00:00 UTC, exits from the price paid) — the comparison that counts now

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 545 / 77 / 0 | 539 | 21% | +0.3411 | -0.1935 | **-0.0804** | -43.3357 | 15.728 (top-ups 139.42) | -45.194 | 6 | 0 |
| `m1_random` | 576 / 82 / 14 | 576 | 21% | +0.3825 | -0.1980 | **-0.0740** | -42.6419 | 15.913 (top-ups 138.12) | -42.844 | 0 | 0 |

- Exit reasons: {'stop_loss': 691, 'take_profit': 209, 'no_volume_15m': 215}
- Sells priced by the verified curve formula because Jupiter had no route: 710
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +0.757, m1_random +1.864
- Circuit breakers fired: 40
- Stream gaps logged: 44341

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.
