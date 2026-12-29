# Paper bot check-in (2026-12-29 00:21 UTC)

> PAPER ONLY. Fills = live Jupiter quotes (worse of two, 2 s apart) + measured costs (COST_FACTORS.md).

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 1524 / 249 / 21 | 1514 | 22% | +0.2969 | -0.2073 | **-0.0948** | -143.4600 | 15.410 (top-ups 139.42) | -144.371 | 10 | 0 |
| `m1_random` | 1571 / 192 / 129 | 1571 | 23% | +0.2966 | -0.2074 | **-0.0896** | -140.8386 | 16.810 (top-ups 138.12) | -141.471 | 0 | 0 |

- Exit reasons: {'take_profit': 696, 'stop_loss': 1975, 'no_volume_15m': 413, 'max_hold_60m': 1}
- Sells priced by the verified curve formula because Jupiter had no route: 1540
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +3.643, m1_random +8.491
- Circuit breakers fired: 136
- Stream gaps logged: 148285

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.

## Since amendment B2 (2026-11-24 00:00 UTC, exits from the price paid) — the comparison that counts now

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 542 / 77 / 0 | 532 | 21% | +0.3410 | -0.1938 | **-0.0812** | -43.1883 | 15.410 (top-ups 139.42) | -45.194 | 10 | 0 |
| `m1_random` | 573 / 82 / 14 | 573 | 21% | +0.3825 | -0.1973 | **-0.0729** | -41.7449 | 16.810 (top-ups 138.12) | -41.947 | 0 | 0 |

- Exit reasons: {'stop_loss': 685, 'take_profit': 208, 'no_volume_15m': 212}
- Sells priced by the verified curve formula because Jupiter had no route: 700
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +0.757, m1_random +1.864
- Circuit breakers fired: 40
- Stream gaps logged: 44321

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.
