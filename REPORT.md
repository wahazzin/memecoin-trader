# Paper bot check-in (2026-12-02 00:48 UTC)

> PAPER ONLY. Fills = live Jupiter quotes (worse of two, 2 s apart) + measured costs (COST_FACTORS.md).

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 1270 / 214 / 21 | 1266 | 23% | +0.2865 | -0.2088 | **-0.0938** | -118.7421 | 12.473 (top-ups 111.78) | -119.669 | 4 | 0 |
| `m1_random` | 1249 / 140 / 119 | 1249 | 24% | +0.2834 | -0.2082 | **-0.0913** | -113.9983 | 15.986 (top-ups 110.33) | -116.312 | 0 | 0 |

- Exit reasons: {'take_profit': 605, 'stop_loss': 1609, 'no_volume_15m': 300, 'max_hold_60m': 1}
- Sells priced by the verified curve formula because Jupiter had no route: 1158
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +3.505, m1_random +7.336
- Circuit breakers fired: 112
- Stream gaps logged: 129587

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.

## Since amendment B2 (2026-11-24 00:00 UTC, exits from the price paid) — the comparison that counts now

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 288 / 42 / 0 | 284 | 24% | +0.3246 | -0.1877 | **-0.0650** | -18.4705 | 12.473 (top-ups 111.78) | -20.492 | 4 | 0 |
| `m1_random` | 251 / 30 / 4 | 251 | 21% | +0.4223 | -0.1883 | **-0.0594** | -14.9045 | 15.986 (top-ups 110.33) | -16.788 | 0 | 0 |

- Exit reasons: {'stop_loss': 319, 'take_profit': 117, 'no_volume_15m': 99}
- Sells priced by the verified curve formula because Jupiter had no route: 318
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +0.619, m1_random +0.709
- Circuit breakers fired: 16
- Stream gaps logged: 25623

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.
