# Paper bot check-in (2026-11-29 00:33 UTC)

> PAPER ONLY. Fills = live Jupiter quotes (worse of two, 2 s apart) + measured costs (COST_FACTORS.md).

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 1149 / 193 / 21 | 1147 | 23% | +0.2827 | -0.2114 | **-0.0964** | -110.5472 | 6.854 (top-ups 97.55) | -111.181 | 3 | 0 |
| `m1_random` | 1112 / 124 / 118 | 1112 | 24% | +0.2568 | -0.2108 | **-0.0989** | -109.9951 | 5.998 (top-ups 96.30) | -110.454 | 0 | 0 |

- Exit reasons: {'take_profit': 550, 'stop_loss': 1458, 'no_volume_15m': 250, 'max_hold_60m': 1}
- Sells priced by the verified curve formula because Jupiter had no route: 1001
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +3.341, m1_random +7.087
- Circuit breakers fired: 106
- Stream gaps logged: 120483

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.

## Since amendment B2 (2026-11-24 00:00 UTC, exits from the price paid) — the comparison that counts now

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 168 / 21 / 0 | 165 | 25% | +0.3254 | -0.1904 | **-0.0623** | -10.2756 | 6.854 (top-ups 97.55) | -12.003 | 2 | 0 |
| `m1_random` | 114 / 14 / 3 | 114 | 19% | +0.2958 | -0.1892 | **-0.0956** | -10.9014 | 5.998 (top-ups 96.30) | -10.930 | 0 | 0 |

- Exit reasons: {'stop_loss': 168, 'take_profit': 62, 'no_volume_15m': 49}
- Sells priced by the verified curve formula because Jupiter had no route: 161
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +0.455, m1_random +0.461
- Circuit breakers fired: 10
- Stream gaps logged: 16519

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.
