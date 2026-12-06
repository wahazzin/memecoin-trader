# Paper bot check-in (2026-12-06 00:19 UTC)

> PAPER ONLY. Fills = live Jupiter quotes (worse of two, 2 s apart) + measured costs (COST_FACTORS.md).

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 1323 / 221 / 21 | 1321 | 23% | +0.2885 | -0.2071 | **-0.0950** | -125.4295 | 5.784 (top-ups 111.78) | -126.358 | 2 | 0 |
| `m1_random` | 1347 / 154 / 125 | 1347 | 24% | +0.2851 | -0.2091 | **-0.0917** | -123.4571 | 6.446 (top-ups 110.33) | -124.037 | 0 | 0 |

- Exit reasons: {'take_profit': 625, 'stop_loss': 1709, 'no_volume_15m': 333, 'max_hold_60m': 1}
- Sells priced by the verified curve formula because Jupiter had no route: 1253
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +3.590, m1_random +7.890
- Circuit breakers fired: 121
- Stream gaps logged: 132506

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.

## Since amendment B2 (2026-11-24 00:00 UTC, exits from the price paid) — the comparison that counts now

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 341 / 49 / 0 | 339 | 22% | +0.3302 | -0.1852 | **-0.0742** | -25.1578 | 5.784 (top-ups 111.78) | -27.180 | 2 | 0 |
| `m1_random` | 349 / 44 / 10 | 349 | 22% | +0.3875 | -0.1971 | **-0.0698** | -24.3634 | 6.446 (top-ups 110.33) | -24.513 | 0 | 0 |

- Exit reasons: {'stop_loss': 419, 'take_profit': 137, 'no_volume_15m': 132}
- Sells priced by the verified curve formula because Jupiter had no route: 413
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +0.704, m1_random +1.263
- Circuit breakers fired: 25
- Stream gaps logged: 28542

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.
