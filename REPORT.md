# Paper bot check-in (2026-12-05 00:03 UTC)

> PAPER ONLY. Fills = live Jupiter quotes (worse of two, 2 s apart) + measured costs (COST_FACTORS.md).

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 1316 / 219 / 21 | 1315 | 23% | +0.2885 | -0.2071 | **-0.0944** | -124.1767 | 7.073 (top-ups 111.78) | -125.069 | 1 | 0 |
| `m1_random` | 1333 / 153 / 125 | 1333 | 24% | +0.2871 | -0.2092 | **-0.0912** | -121.5094 | 8.444 (top-ups 110.33) | -122.041 | 0 | 0 |

- Exit reasons: {'take_profit': 624, 'stop_loss': 1694, 'no_volume_15m': 329, 'max_hold_60m': 1}
- Sells priced by the verified curve formula because Jupiter had no route: 1240
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +3.590, m1_random +7.726
- Circuit breakers fired: 119
- Stream gaps logged: 132200

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.

## Since amendment B2 (2026-11-24 00:00 UTC, exits from the price paid) — the comparison that counts now

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 334 / 47 / 0 | 333 | 22% | +0.3302 | -0.1847 | **-0.0718** | -23.9050 | 7.073 (top-ups 111.78) | -25.892 | 1 | 0 |
| `m1_random` | 335 / 43 / 10 | 335 | 22% | +0.4001 | -0.1970 | **-0.0669** | -22.4156 | 8.444 (top-ups 110.33) | -22.517 | 0 | 0 |

- Exit reasons: {'stop_loss': 404, 'take_profit': 136, 'no_volume_15m': 128}
- Sells priced by the verified curve formula because Jupiter had no route: 400
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +0.704, m1_random +1.099
- Circuit breakers fired: 23
- Stream gaps logged: 28236

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.
