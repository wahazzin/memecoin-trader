# Paper bot check-in (2026-11-29 00:28 UTC)

> PAPER ONLY. Fills = live Jupiter quotes (worse of two, 2 s apart) + measured costs (COST_FACTORS.md).

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 1144 / 193 / 21 | 1139 | 23% | +0.2827 | -0.2120 | **-0.0961** | -109.4104 | 7.591 (top-ups 97.55) | -111.181 | 5 | 0 |
| `m1_random` | 1110 / 124 / 118 | 1109 | 24% | +0.2568 | -0.2108 | **-0.0986** | -109.3833 | 6.558 (top-ups 96.30) | -109.894 | 1 | 0 |

- Exit reasons: {'take_profit': 549, 'stop_loss': 1453, 'no_volume_15m': 245, 'max_hold_60m': 1}
- Sells priced by the verified curve formula because Jupiter had no route: 994
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +3.333, m1_random +7.087
- Circuit breakers fired: 106
- Stream gaps logged: 120483

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.

## Since amendment B2 (2026-11-24 00:00 UTC, exits from the price paid) — the comparison that counts now

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 162 / 21 / 0 | 157 | 26% | +0.3254 | -0.1938 | **-0.0582** | -9.1387 | 7.591 (top-ups 97.55) | -12.003 | 5 | 0 |
| `m1_random` | 112 / 14 / 3 | 111 | 20% | +0.2958 | -0.1887 | **-0.0927** | -10.2895 | 6.558 (top-ups 96.30) | -10.370 | 0 | 0 |

- Exit reasons: {'stop_loss': 163, 'take_profit': 61, 'no_volume_15m': 44}
- Sells priced by the verified curve formula because Jupiter had no route: 154
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +0.447, m1_random +0.461
- Circuit breakers fired: 10
- Stream gaps logged: 16519

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.
