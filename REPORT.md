# Paper bot check-in (2026-12-04 00:33 UTC)

> PAPER ONLY. Fills = live Jupiter quotes (worse of two, 2 s apart) + measured costs (COST_FACTORS.md).

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 1311 / 219 / 21 | 1311 | 23% | +0.2885 | -0.2067 | **-0.0937** | -122.8765 | 8.400 (top-ups 111.78) | -123.753 | 0 | 0 |
| `m1_random` | 1310 / 146 / 124 | 1310 | 24% | +0.2870 | -0.2078 | **-0.0911** | -119.3426 | 10.626 (top-ups 110.33) | -121.526 | 0 | 0 |

- Exit reasons: {'take_profit': 619, 'stop_loss': 1675, 'no_volume_15m': 326, 'max_hold_60m': 1}
- Sells priced by the verified curve formula because Jupiter had no route: 1230
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +3.568, m1_random +7.451
- Circuit breakers fired: 117
- Stream gaps logged: 131441

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.

## Since amendment B2 (2026-11-24 00:00 UTC, exits from the price paid) — the comparison that counts now

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 329 / 47 / 0 | 329 | 22% | +0.3302 | -0.1825 | **-0.0687** | -22.6048 | 8.400 (top-ups 111.78) | -24.575 | 0 | 0 |
| `m1_random` | 312 / 36 / 9 | 312 | 21% | +0.4139 | -0.1909 | **-0.0649** | -20.2488 | 10.626 (top-ups 110.33) | -22.002 | 0 | 0 |

- Exit reasons: {'stop_loss': 385, 'take_profit': 131, 'no_volume_15m': 125}
- Sells priced by the verified curve formula because Jupiter had no route: 390
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +0.682, m1_random +0.824
- Circuit breakers fired: 21
- Stream gaps logged: 27477

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.
