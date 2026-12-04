# Paper bot check-in (2026-12-04 00:06 UTC)

> PAPER ONLY. Fills = live Jupiter quotes (worse of two, 2 s apart) + measured costs (COST_FACTORS.md).

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 1298 / 216 / 21 | 1295 | 23% | +0.2885 | -0.2077 | **-0.0939** | -121.5990 | 9.447 (top-ups 111.78) | -122.695 | 3 | 0 |
| `m1_random` | 1293 / 145 / 122 | 1292 | 23% | +0.2834 | -0.2077 | **-0.0929** | -120.0625 | 10.253 (top-ups 110.33) | -120.441 | 1 | 0 |

- Exit reasons: {'take_profit': 611, 'stop_loss': 1656, 'no_volume_15m': 319, 'max_hold_60m': 1}
- Sells priced by the verified curve formula because Jupiter had no route: 1206
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +3.565, m1_random +7.381
- Circuit breakers fired: 116
- Stream gaps logged: 131422

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.

## Since amendment B2 (2026-11-24 00:00 UTC, exits from the price paid) — the comparison that counts now

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 316 / 44 / 0 | 313 | 23% | +0.3314 | -0.1854 | **-0.0681** | -21.3273 | 9.447 (top-ups 111.78) | -23.517 | 3 | 0 |
| `m1_random` | 295 / 35 / 7 | 294 | 20% | +0.4104 | -0.1897 | **-0.0713** | -20.9687 | 10.253 (top-ups 110.33) | -20.917 | 1 | 0 |

- Exit reasons: {'stop_loss': 366, 'take_profit': 123, 'no_volume_15m': 118}
- Sells priced by the verified curve formula because Jupiter had no route: 366
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +0.679, m1_random +0.754
- Circuit breakers fired: 20
- Stream gaps logged: 27458

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.
