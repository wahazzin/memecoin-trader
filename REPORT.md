# Paper bot check-in (2026-11-29 00:07 UTC)

> PAPER ONLY. Fills = live Jupiter quotes (worse of two, 2 s apart) + measured costs (COST_FACTORS.md).

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 1119 / 190 / 21 | 1116 | 23% | +0.2808 | -0.2136 | **-0.0984** | -109.7994 | 6.731 (top-ups 97.55) | -111.181 | 3 | 0 |
| `m1_random` | 1103 / 124 / 118 | 1103 | 24% | +0.2569 | -0.2113 | **-0.0988** | -109.0026 | 6.992 (top-ups 96.30) | -109.460 | 0 | 0 |

- Exit reasons: {'take_profit': 539, 'stop_loss': 1442, 'no_volume_15m': 237, 'max_hold_60m': 1}
- Sells priced by the verified curve formula because Jupiter had no route: 977
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +3.198, m1_random +7.042
- Circuit breakers fired: 106
- Stream gaps logged: 120465

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.

## Since amendment B2 (2026-11-24 00:00 UTC, exits from the price paid) — the comparison that counts now

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 137 / 18 / 0 | 134 | 25% | +0.3196 | -0.2039 | **-0.0711** | -9.5277 | 6.731 (top-ups 97.55) | -12.003 | 3 | 0 |
| `m1_random` | 105 / 14 / 3 | 105 | 20% | +0.2988 | -0.1927 | **-0.0944** | -9.9089 | 6.992 (top-ups 96.30) | -9.936 | 0 | 0 |

- Exit reasons: {'stop_loss': 152, 'take_profit': 51, 'no_volume_15m': 36}
- Sells priced by the verified curve formula because Jupiter had no route: 137
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +0.312, m1_random +0.415
- Circuit breakers fired: 10
- Stream gaps logged: 16501

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.
