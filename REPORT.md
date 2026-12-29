# Paper bot check-in (2026-12-29 00:16 UTC)

> PAPER ONLY. Fills = live Jupiter quotes (worse of two, 2 s apart) + measured costs (COST_FACTORS.md).

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 1516 / 249 / 21 | 1509 | 22% | +0.2973 | -0.2077 | **-0.0949** | -143.2646 | 15.935 (top-ups 139.42) | -143.846 | 7 | 0 |
| `m1_random` | 1569 / 192 / 129 | 1569 | 23% | +0.2960 | -0.2072 | **-0.0899** | -140.9886 | 16.879 (top-ups 138.12) | -141.402 | 0 | 0 |

- Exit reasons: {'take_profit': 694, 'stop_loss': 1972, 'no_volume_15m': 411, 'max_hold_60m': 1}
- Sells priced by the verified curve formula because Jupiter had no route: 1534
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +3.643, m1_random +8.467
- Circuit breakers fired: 136
- Stream gaps logged: 148265

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.

## Since amendment B2 (2026-11-24 00:00 UTC, exits from the price paid) — the comparison that counts now

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 534 / 77 / 0 | 527 | 21% | +0.3426 | -0.1948 | **-0.0816** | -42.9929 | 15.935 (top-ups 139.42) | -44.669 | 7 | 0 |
| `m1_random` | 571 / 82 / 14 | 571 | 21% | +0.3814 | -0.1969 | **-0.0734** | -41.8948 | 16.879 (top-ups 138.12) | -41.878 | 0 | 0 |

- Exit reasons: {'stop_loss': 682, 'take_profit': 206, 'no_volume_15m': 210}
- Sells priced by the verified curve formula because Jupiter had no route: 694
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +0.757, m1_random +1.841
- Circuit breakers fired: 40
- Stream gaps logged: 44301

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.
