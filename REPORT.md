# Paper bot check-in (2026-12-22 18:11 UTC)

> PAPER ONLY. Fills = live Jupiter quotes (worse of two, 2 s apart) + measured costs (COST_FACTORS.md).

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 1386 / 230 / 21 | 1382 | 23% | +0.2951 | -0.2061 | **-0.0933** | -128.9498 | 16.683 (top-ups 125.99) | -129.671 | 4 | 0 |
| `m1_random` | 1376 / 157 / 128 | 1374 | 24% | +0.2878 | -0.2086 | **-0.0916** | -125.8442 | 18.469 (top-ups 124.80) | -126.485 | 2 | 0 |

- Exit reasons: {'take_profit': 642, 'stop_loss': 1762, 'no_volume_15m': 351, 'max_hold_60m': 1}
- Sells priced by the verified curve formula because Jupiter had no route: 1322
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +3.617, m1_random +8.021
- Circuit breakers fired: 123
- Stream gaps logged: 132641

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.

## Since amendment B2 (2026-11-24 00:00 UTC, exits from the price paid) — the comparison that counts now

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 404 / 58 / 0 | 400 | 21% | +0.3487 | -0.1851 | **-0.0717** | -28.6781 | 16.683 (top-ups 125.99) | -30.493 | 4 | 0 |
| `m1_random` | 378 / 47 / 13 | 376 | 21% | +0.3929 | -0.1966 | **-0.0711** | -26.7504 | 18.469 (top-ups 124.80) | -26.961 | 2 | 0 |

- Exit reasons: {'stop_loss': 472, 'take_profit': 154, 'no_volume_15m': 150}
- Sells priced by the verified curve formula because Jupiter had no route: 482
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +0.731, m1_random +1.394
- Circuit breakers fired: 27
- Stream gaps logged: 28677

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.
