# Paper bot check-in (2026-12-27 00:04 UTC)

> PAPER ONLY. Fills = live Jupiter quotes (worse of two, 2 s apart) + measured costs (COST_FACTORS.md).

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 1460 / 240 / 21 | 1457 | 22% | +0.2945 | -0.2063 | **-0.0953** | -138.8085 | 7.188 (top-ups 125.99) | -139.166 | 3 | 0 |
| `m1_random` | 1512 / 182 / 129 | 1509 | 24% | +0.2917 | -0.2080 | **-0.0905** | -136.4892 | 7.815 (top-ups 124.80) | -137.139 | 3 | 0 |

- Exit reasons: {'take_profit': 677, 'stop_loss': 1897, 'no_volume_15m': 391, 'max_hold_60m': 1}
- Sells priced by the verified curve formula because Jupiter had no route: 1455
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +3.643, m1_random +8.424
- Circuit breakers fired: 133
- Stream gaps logged: 140438

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.

## Since amendment B2 (2026-11-24 00:00 UTC, exits from the price paid) — the comparison that counts now

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 478 / 68 / 0 | 475 | 20% | +0.3399 | -0.1892 | **-0.0811** | -38.5368 | 7.188 (top-ups 125.99) | -39.989 | 3 | 0 |
| `m1_random` | 514 / 72 / 14 | 511 | 22% | +0.3763 | -0.1979 | **-0.0732** | -37.3954 | 7.815 (top-ups 124.80) | -37.615 | 3 | 0 |

- Exit reasons: {'stop_loss': 607, 'take_profit': 189, 'no_volume_15m': 190}
- Sells priced by the verified curve formula because Jupiter had no route: 615
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +0.757, m1_random +1.798
- Circuit breakers fired: 37
- Stream gaps logged: 36474

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.
