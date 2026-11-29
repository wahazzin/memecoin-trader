# Paper bot check-in (2026-11-29 00:22 UTC)

> PAPER ONLY. Fills = live Jupiter quotes (worse of two, 2 s apart) + measured costs (COST_FACTORS.md).

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 1139 / 192 / 21 | 1131 | 24% | +0.2831 | -0.2133 | **-0.0965** | -109.1679 | 7.735 (top-ups 97.55) | -111.181 | 8 | 0 |
| `m1_random` | 1109 / 124 / 118 | 1106 | 24% | +0.2568 | -0.2113 | **-0.0987** | -109.2038 | 6.672 (top-ups 96.30) | -109.780 | 3 | 0 |

- Exit reasons: {'take_profit': 549, 'stop_loss': 1448, 'no_volume_15m': 239, 'max_hold_60m': 1}
- Sells priced by the verified curve formula because Jupiter had no route: 986
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +3.333, m1_random +7.053
- Circuit breakers fired: 106
- Stream gaps logged: 120479

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.

## Since amendment B2 (2026-11-24 00:00 UTC, exits from the price paid) — the comparison that counts now

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 157 / 20 / 0 | 149 | 27% | +0.3286 | -0.2022 | **-0.0597** | -8.8962 | 7.735 (top-ups 97.55) | -12.003 | 8 | 0 |
| `m1_random` | 111 / 14 / 3 | 108 | 20% | +0.2958 | -0.1932 | **-0.0936** | -10.1100 | 6.672 (top-ups 96.30) | -10.256 | 3 | 0 |

- Exit reasons: {'stop_loss': 158, 'take_profit': 61, 'no_volume_15m': 38}
- Sells priced by the verified curve formula because Jupiter had no route: 146
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +0.447, m1_random +0.426
- Circuit breakers fired: 10
- Stream gaps logged: 16515

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.
