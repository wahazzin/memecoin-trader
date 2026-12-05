# Paper bot check-in (2026-12-05 00:19 UTC)

> PAPER ONLY. Fills = live Jupiter quotes (worse of two, 2 s apart) + measured costs (COST_FACTORS.md).

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 1316 / 219 / 21 | 1316 | 23% | +0.2885 | -0.2069 | **-0.0944** | -124.1967 | 7.075 (top-ups 111.78) | -125.069 | 0 | 0 |
| `m1_random` | 1343 / 153 / 125 | 1340 | 24% | +0.2863 | -0.2097 | **-0.0920** | -123.2139 | 7.631 (top-ups 110.33) | -122.852 | 3 | 0 |

- Exit reasons: {'take_profit': 624, 'stop_loss': 1701, 'no_volume_15m': 330, 'max_hold_60m': 1}
- Sells priced by the verified curve formula because Jupiter had no route: 1245
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +3.590, m1_random +7.752
- Circuit breakers fired: 120
- Stream gaps logged: 132200

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.

## Since amendment B2 (2026-11-24 00:00 UTC, exits from the price paid) — the comparison that counts now

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 334 / 47 / 0 | 334 | 22% | +0.3302 | -0.1840 | **-0.0716** | -23.9250 | 7.075 (top-ups 111.78) | -25.892 | 0 | 0 |
| `m1_random` | 345 / 43 / 10 | 342 | 22% | +0.3954 | -0.1992 | **-0.0705** | -24.1201 | 7.631 (top-ups 110.33) | -23.328 | 3 | 0 |

- Exit reasons: {'stop_loss': 411, 'take_profit': 136, 'no_volume_15m': 129}
- Sells priced by the verified curve formula because Jupiter had no route: 405
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +0.704, m1_random +1.126
- Circuit breakers fired: 24
- Stream gaps logged: 28236

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.
