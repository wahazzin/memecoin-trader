# Paper bot check-in (2026-12-22 18:01 UTC)

> PAPER ONLY. Fills = live Jupiter quotes (worse of two, 2 s apart) + measured costs (COST_FACTORS.md).

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 1378 / 230 / 21 | 1370 | 23% | +0.2951 | -0.2067 | **-0.0928** | -127.1560 | 18.507 (top-ups 125.99) | -127.847 | 8 | 0 |
| `m1_random` | 1372 / 156 / 128 | 1370 | 24% | +0.2878 | -0.2091 | **-0.0916** | -125.4904 | 18.877 (top-ups 124.80) | -126.077 | 2 | 0 |

- Exit reasons: {'take_profit': 642, 'stop_loss': 1753, 'no_volume_15m': 344, 'max_hold_60m': 1}
- Sells priced by the verified curve formula because Jupiter had no route: 1310
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +3.617, m1_random +8.002
- Circuit breakers fired: 122
- Stream gaps logged: 132593

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.

## Since amendment B2 (2026-11-24 00:00 UTC, exits from the price paid) — the comparison that counts now

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 396 / 58 / 0 | 388 | 22% | +0.3487 | -0.1865 | **-0.0693** | -26.8843 | 18.507 (top-ups 125.99) | -28.669 | 8 | 0 |
| `m1_random` | 374 / 46 / 13 | 372 | 22% | +0.3929 | -0.1981 | **-0.0710** | -26.3966 | 18.877 (top-ups 124.80) | -26.553 | 2 | 0 |

- Exit reasons: {'stop_loss': 463, 'take_profit': 154, 'no_volume_15m': 143}
- Sells priced by the verified curve formula because Jupiter had no route: 470
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +0.731, m1_random +1.376
- Circuit breakers fired: 26
- Stream gaps logged: 28629

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.
