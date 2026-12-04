# Paper bot check-in (2026-12-04 00:12 UTC)

> PAPER ONLY. Fills = live Jupiter quotes (worse of two, 2 s apart) + measured costs (COST_FACTORS.md).

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 1311 / 219 / 21 | 1306 | 23% | +0.2885 | -0.2075 | **-0.0939** | -122.6907 | 9.743 (top-ups 111.78) | -122.695 | 5 | 0 |
| `m1_random` | 1298 / 146 / 122 | 1298 | 23% | +0.2836 | -0.2079 | **-0.0931** | -120.8806 | 9.679 (top-ups 110.33) | -120.803 | 0 | 0 |

- Exit reasons: {'take_profit': 614, 'stop_loss': 1670, 'no_volume_15m': 319, 'max_hold_60m': 1}
- Sells priced by the verified curve formula because Jupiter had no route: 1218
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +3.568, m1_random +7.381
- Circuit breakers fired: 116
- Stream gaps logged: 131430

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.

## Since amendment B2 (2026-11-24 00:00 UTC, exits from the price paid) — the comparison that counts now

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 329 / 47 / 0 | 324 | 23% | +0.3302 | -0.1854 | **-0.0692** | -22.4190 | 9.743 (top-ups 111.78) | -23.517 | 5 | 0 |
| `m1_random` | 300 / 36 / 7 | 300 | 20% | +0.4092 | -0.1906 | **-0.0726** | -21.7868 | 9.679 (top-ups 110.33) | -21.279 | 0 | 0 |

- Exit reasons: {'stop_loss': 380, 'take_profit': 126, 'no_volume_15m': 118}
- Sells priced by the verified curve formula because Jupiter had no route: 378
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +0.682, m1_random +0.754
- Circuit breakers fired: 20
- Stream gaps logged: 27466

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.
