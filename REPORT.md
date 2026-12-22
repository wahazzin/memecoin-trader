# Paper bot check-in (2026-12-22 17:51 UTC)

> PAPER ONLY. Fills = live Jupiter quotes (worse of two, 2 s apart) + measured costs (COST_FACTORS.md).

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 1359 / 228 / 21 | 1349 | 23% | +0.2941 | -0.2061 | **-0.0923** | -124.4589 | 20.767 (top-ups 125.99) | -126.627 | 10 | 0 |
| `m1_random` | 1370 / 156 / 128 | 1368 | 24% | +0.2878 | -0.2095 | **-0.0917** | -125.4379 | 18.921 (top-ups 124.80) | -126.033 | 2 | 0 |

- Exit reasons: {'take_profit': 639, 'stop_loss': 1739, 'no_volume_15m': 338, 'max_hold_60m': 1}
- Sells priced by the verified curve formula because Jupiter had no route: 1293
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +3.590, m1_random +8.002
- Circuit breakers fired: 122
- Stream gaps logged: 132554

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.

## Since amendment B2 (2026-11-24 00:00 UTC, exits from the price paid) — the comparison that counts now

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 377 / 56 / 0 | 367 | 22% | +0.3475 | -0.1830 | **-0.0659** | -24.1872 | 20.767 (top-ups 125.99) | -27.450 | 9 | 0 |
| `m1_random` | 372 / 46 / 13 | 370 | 22% | +0.3929 | -0.1992 | **-0.0712** | -26.3441 | 18.921 (top-ups 124.80) | -26.509 | 2 | 0 |

- Exit reasons: {'stop_loss': 449, 'take_profit': 151, 'no_volume_15m': 137}
- Sells priced by the verified curve formula because Jupiter had no route: 453
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +0.704, m1_random +1.376
- Circuit breakers fired: 26
- Stream gaps logged: 28590

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.
