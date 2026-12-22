# Paper bot check-in (2026-12-22 17:46 UTC)

> PAPER ONLY. Fills = live Jupiter quotes (worse of two, 2 s apart) + measured costs (COST_FACTORS.md).

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 1341 / 227 / 21 | 1333 | 23% | +0.2912 | -0.2062 | **-0.0942** | -125.6149 | 19.727 (top-ups 125.99) | -126.627 | 8 | 0 |
| `m1_random` | 1369 / 156 / 128 | 1368 | 24% | +0.2878 | -0.2095 | **-0.0917** | -125.4379 | 18.946 (top-ups 124.80) | -126.008 | 1 | 0 |

- Exit reasons: {'take_profit': 632, 'stop_loss': 1730, 'no_volume_15m': 338, 'max_hold_60m': 1}
- Sells priced by the verified curve formula because Jupiter had no route: 1279
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +3.590, m1_random +8.002
- Circuit breakers fired: 122
- Stream gaps logged: 132542

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.

## Since amendment B2 (2026-11-24 00:00 UTC, exits from the price paid) — the comparison that counts now

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 359 / 55 / 0 | 351 | 21% | +0.3406 | -0.1825 | **-0.0722** | -25.3432 | 19.727 (top-ups 125.99) | -27.450 | 8 | 0 |
| `m1_random` | 371 / 46 / 13 | 370 | 22% | +0.3929 | -0.1992 | **-0.0712** | -26.3441 | 18.946 (top-ups 124.80) | -26.484 | 1 | 0 |

- Exit reasons: {'stop_loss': 440, 'take_profit': 144, 'no_volume_15m': 137}
- Sells priced by the verified curve formula because Jupiter had no route: 439
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +0.704, m1_random +1.376
- Circuit breakers fired: 26
- Stream gaps logged: 28578

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.
