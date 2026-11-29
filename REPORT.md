# Paper bot check-in (2026-11-29 00:12 UTC)

> PAPER ONLY. Fills = live Jupiter quotes (worse of two, 2 s apart) + measured costs (COST_FACTORS.md).

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 1128 / 191 / 21 | 1122 | 23% | +0.2833 | -0.2135 | **-0.0979** | -109.8784 | 7.959 (top-ups 97.55) | -111.181 | 6 | 0 |
| `m1_random` | 1105 / 124 / 118 | 1103 | 24% | +0.2569 | -0.2113 | **-0.0988** | -109.0026 | 6.991 (top-ups 96.30) | -109.462 | 2 | 0 |

- Exit reasons: {'take_profit': 543, 'stop_loss': 1444, 'no_volume_15m': 237, 'max_hold_60m': 1}
- Sells priced by the verified curve formula because Jupiter had no route: 980
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +3.298, m1_random +7.042
- Circuit breakers fired: 106
- Stream gaps logged: 120466

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.

## Since amendment B2 (2026-11-24 00:00 UTC, exits from the price paid) — the comparison that counts now

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 146 / 19 / 0 | 140 | 25% | +0.3369 | -0.2038 | **-0.0686** | -9.6068 | 7.959 (top-ups 97.55) | -12.003 | 6 | 0 |
| `m1_random` | 107 / 14 / 3 | 105 | 20% | +0.2988 | -0.1927 | **-0.0944** | -9.9089 | 6.991 (top-ups 96.30) | -9.937 | 2 | 0 |

- Exit reasons: {'stop_loss': 154, 'take_profit': 55, 'no_volume_15m': 36}
- Sells priced by the verified curve formula because Jupiter had no route: 140
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +0.412, m1_random +0.415
- Circuit breakers fired: 10
- Stream gaps logged: 16502

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.
