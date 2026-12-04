# Paper bot check-in (2026-12-04 01:00 UTC)

> PAPER ONLY. Fills = live Jupiter quotes (worse of two, 2 s apart) + measured costs (COST_FACTORS.md).

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 1311 / 219 / 21 | 1311 | 23% | +0.2885 | -0.2067 | **-0.0937** | -122.8765 | 8.400 (top-ups 111.78) | -123.753 | 0 | 0 |
| `m1_random` | 1322 / 149 / 125 | 1322 | 24% | +0.2872 | -0.2085 | **-0.0908** | -120.0281 | 10.182 (top-ups 110.33) | -121.526 | 0 | 0 |

- Exit reasons: {'take_profit': 623, 'stop_loss': 1683, 'no_volume_15m': 326, 'max_hold_60m': 1}
- Sells priced by the verified curve formula because Jupiter had no route: 1234
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +3.568, m1_random +7.623
- Circuit breakers fired: 117
- Stream gaps logged: 131445

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.

## Since amendment B2 (2026-11-24 00:00 UTC, exits from the price paid) — the comparison that counts now

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 329 / 47 / 0 | 329 | 22% | +0.3302 | -0.1825 | **-0.0687** | -22.6048 | 8.400 (top-ups 111.78) | -24.575 | 0 | 0 |
| `m1_random` | 324 / 39 / 10 | 324 | 22% | +0.4053 | -0.1941 | **-0.0646** | -20.9344 | 10.182 (top-ups 110.33) | -22.002 | 0 | 0 |

- Exit reasons: {'stop_loss': 393, 'take_profit': 135, 'no_volume_15m': 125}
- Sells priced by the verified curve formula because Jupiter had no route: 394
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +0.682, m1_random +0.997
- Circuit breakers fired: 21
- Stream gaps logged: 27481

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.
