# Paper bot check-in (2026-12-05 13:20 UTC)

> PAPER ONLY. Fills = live Jupiter quotes (worse of two, 2 s apart) + measured costs (COST_FACTORS.md).

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 1316 / 219 / 21 | 1316 | 23% | +0.2885 | -0.2069 | **-0.0944** | -124.1967 | 7.075 (top-ups 111.78) | -125.069 | 0 | 0 |
| `m1_random` | 1343 / 153 / 125 | 1343 | 24% | +0.2855 | -0.2093 | **-0.0918** | -123.2506 | 6.696 (top-ups 110.33) | -123.788 | 0 | 0 |

- Exit reasons: {'take_profit': 624, 'stop_loss': 1701, 'no_volume_15m': 333, 'max_hold_60m': 1}
- Sells priced by the verified curve formula because Jupiter had no route: 1248
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +3.590, m1_random +7.752
- Circuit breakers fired: 120
- Stream gaps logged: 132224

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.

## Since amendment B2 (2026-11-24 00:00 UTC, exits from the price paid) — the comparison that counts now

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 334 / 47 / 0 | 334 | 22% | +0.3302 | -0.1840 | **-0.0716** | -23.9250 | 7.075 (top-ups 111.78) | -25.892 | 0 | 0 |
| `m1_random` | 345 / 43 / 10 | 345 | 22% | +0.3902 | -0.1979 | **-0.0700** | -24.1569 | 6.696 (top-ups 110.33) | -24.264 | 0 | 0 |

- Exit reasons: {'stop_loss': 411, 'take_profit': 136, 'no_volume_15m': 132}
- Sells priced by the verified curve formula because Jupiter had no route: 408
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +0.704, m1_random +1.126
- Circuit breakers fired: 24
- Stream gaps logged: 28260

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.
