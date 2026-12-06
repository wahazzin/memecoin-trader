# Paper bot check-in (2026-12-06 00:41 UTC)

> PAPER ONLY. Fills = live Jupiter quotes (worse of two, 2 s apart) + measured costs (COST_FACTORS.md).

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 1323 / 221 / 21 | 1323 | 23% | +0.2885 | -0.2068 | **-0.0948** | -125.4803 | 5.788 (top-ups 111.78) | -126.358 | 0 | 0 |
| `m1_random` | 1357 / 154 / 128 | 1357 | 24% | +0.2883 | -0.2091 | **-0.0907** | -123.0996 | 6.655 (top-ups 110.33) | -124.420 | 0 | 0 |

- Exit reasons: {'take_profit': 628, 'stop_loss': 1714, 'no_volume_15m': 337, 'max_hold_60m': 1}
- Sells priced by the verified curve formula because Jupiter had no route: 1262
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +3.590, m1_random +7.991
- Circuit breakers fired: 121
- Stream gaps logged: 132506

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.

## Since amendment B2 (2026-11-24 00:00 UTC, exits from the price paid) — the comparison that counts now

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 341 / 49 / 0 | 341 | 21% | +0.3302 | -0.1840 | **-0.0739** | -25.2086 | 5.788 (top-ups 111.78) | -27.180 | 0 | 0 |
| `m1_random` | 359 / 44 / 13 | 359 | 22% | +0.3967 | -0.1977 | **-0.0669** | -24.0058 | 6.655 (top-ups 110.33) | -24.896 | 0 | 0 |

- Exit reasons: {'stop_loss': 424, 'take_profit': 140, 'no_volume_15m': 136}
- Sells priced by the verified curve formula because Jupiter had no route: 422
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +0.704, m1_random +1.365
- Circuit breakers fired: 25
- Stream gaps logged: 28542

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.
