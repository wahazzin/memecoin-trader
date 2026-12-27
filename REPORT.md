# Paper bot check-in (2026-12-27 00:09 UTC)

> PAPER ONLY. Fills = live Jupiter quotes (worse of two, 2 s apart) + measured costs (COST_FACTORS.md).

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 1460 / 240 / 21 | 1457 | 22% | +0.2945 | -0.2063 | **-0.0953** | -138.8085 | 6.566 (top-ups 125.99) | -139.787 | 3 | 0 |
| `m1_random` | 1513 / 182 / 129 | 1511 | 23% | +0.2917 | -0.2080 | **-0.0906** | -136.9094 | 7.390 (top-ups 124.80) | -137.564 | 2 | 0 |

- Exit reasons: {'take_profit': 677, 'stop_loss': 1899, 'no_volume_15m': 391, 'max_hold_60m': 1}
- Sells priced by the verified curve formula because Jupiter had no route: 1456
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +3.643, m1_random +8.428
- Circuit breakers fired: 133
- Stream gaps logged: 140449

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.

## Since amendment B2 (2026-11-24 00:00 UTC, exits from the price paid) — the comparison that counts now

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 478 / 68 / 0 | 475 | 20% | +0.3399 | -0.1892 | **-0.0811** | -38.5368 | 6.566 (top-ups 125.99) | -40.610 | 3 | 0 |
| `m1_random` | 515 / 72 / 14 | 513 | 22% | +0.3763 | -0.1980 | **-0.0737** | -37.8156 | 7.390 (top-ups 124.80) | -38.040 | 2 | 0 |

- Exit reasons: {'stop_loss': 609, 'take_profit': 189, 'no_volume_15m': 190}
- Sells priced by the verified curve formula because Jupiter had no route: 616
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +0.757, m1_random +1.801
- Circuit breakers fired: 37
- Stream gaps logged: 36485

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.
