# Paper bot check-in (2026-11-30 13:05 UTC)

> PAPER ONLY. Fills = live Jupiter quotes (worse of two, 2 s apart) + measured costs (COST_FACTORS.md).

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 1182 / 199 / 21 | 1182 | 23% | +0.2805 | -0.2108 | **-0.0969** | -114.5528 | 16.767 (top-ups 111.78) | -115.385 | 0 | 0 |
| `m1_random` | 1207 / 139 / 119 | 1207 | 24% | +0.2734 | -0.2082 | **-0.0937** | -113.1283 | 16.862 (top-ups 110.33) | -113.620 | 0 | 0 |

- Exit reasons: {'take_profit': 582, 'stop_loss': 1536, 'no_volume_15m': 270, 'max_hold_60m': 1}
- Sells priced by the verified curve formula because Jupiter had no route: 1066
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +3.381, m1_random +7.299
- Circuit breakers fired: 110
- Stream gaps logged: 123142

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.

## Since amendment B2 (2026-11-24 00:00 UTC, exits from the price paid) — the comparison that counts now

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 200 / 27 / 0 | 200 | 24% | +0.3065 | -0.1907 | **-0.0714** | -14.2811 | 16.767 (top-ups 111.78) | -16.208 | 0 | 0 |
| `m1_random` | 209 / 29 / 4 | 209 | 21% | +0.3874 | -0.1849 | **-0.0672** | -14.0345 | 16.862 (top-ups 110.33) | -14.096 | 0 | 0 |

- Exit reasons: {'stop_loss': 246, 'take_profit': 94, 'no_volume_15m': 69}
- Sells priced by the verified curve formula because Jupiter had no route: 226
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +0.495, m1_random +0.672
- Circuit breakers fired: 14
- Stream gaps logged: 19178

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.
