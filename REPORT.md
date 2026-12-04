# Paper bot check-in (2026-12-04 15:59 UTC)

> PAPER ONLY. Fills = live Jupiter quotes (worse of two, 2 s apart) + measured costs (COST_FACTORS.md).

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 1311 / 219 / 21 | 1311 | 23% | +0.2885 | -0.2067 | **-0.0937** | -122.8765 | 8.400 (top-ups 111.78) | -123.753 | 0 | 0 |
| `m1_random` | 1333 / 152 / 125 | 1333 | 24% | +0.2871 | -0.2092 | **-0.0912** | -121.5094 | 8.444 (top-ups 110.33) | -122.041 | 0 | 0 |

- Exit reasons: {'take_profit': 624, 'stop_loss': 1690, 'no_volume_15m': 329, 'max_hold_60m': 1}
- Sells priced by the verified curve formula because Jupiter had no route: 1238
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +3.568, m1_random +7.726
- Circuit breakers fired: 118
- Stream gaps logged: 131969

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.

## Since amendment B2 (2026-11-24 00:00 UTC, exits from the price paid) — the comparison that counts now

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 329 / 47 / 0 | 329 | 22% | +0.3302 | -0.1825 | **-0.0687** | -22.6048 | 8.400 (top-ups 111.78) | -24.575 | 0 | 0 |
| `m1_random` | 335 / 42 / 10 | 335 | 22% | +0.4001 | -0.1970 | **-0.0669** | -22.4156 | 8.444 (top-ups 110.33) | -22.517 | 0 | 0 |

- Exit reasons: {'stop_loss': 400, 'take_profit': 136, 'no_volume_15m': 128}
- Sells priced by the verified curve formula because Jupiter had no route: 398
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +0.682, m1_random +1.099
- Circuit breakers fired: 22
- Stream gaps logged: 28005

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.
