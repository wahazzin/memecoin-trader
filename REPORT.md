# Paper bot check-in (2026-12-06 01:13 UTC)

> PAPER ONLY. Fills = live Jupiter quotes (worse of two, 2 s apart) + measured costs (COST_FACTORS.md).

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 1323 / 221 / 21 | 1323 | 23% | +0.2885 | -0.2068 | **-0.0948** | -125.4803 | 5.788 (top-ups 111.78) | -126.358 | 0 | 0 |
| `m1_random` | 1365 / 155 / 128 | 1364 | 24% | +0.2883 | -0.2091 | **-0.0913** | -124.5116 | 5.527 (top-ups 110.33) | -124.956 | 1 | 0 |

- Exit reasons: {'take_profit': 628, 'stop_loss': 1721, 'no_volume_15m': 337, 'max_hold_60m': 1}
- Sells priced by the verified curve formula because Jupiter had no route: 1266
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +3.590, m1_random +8.002
- Circuit breakers fired: 122
- Stream gaps logged: 132506

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.

## Since amendment B2 (2026-11-24 00:00 UTC, exits from the price paid) — the comparison that counts now

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 341 / 49 / 0 | 341 | 21% | +0.3302 | -0.1840 | **-0.0739** | -25.2086 | 5.788 (top-ups 111.78) | -27.180 | 0 | 0 |
| `m1_random` | 367 / 45 / 13 | 366 | 22% | +0.3967 | -0.1978 | **-0.0694** | -25.4178 | 5.527 (top-ups 110.33) | -25.432 | 1 | 0 |

- Exit reasons: {'stop_loss': 431, 'take_profit': 140, 'no_volume_15m': 136}
- Sells priced by the verified curve formula because Jupiter had no route: 426
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +0.704, m1_random +1.376
- Circuit breakers fired: 26
- Stream gaps logged: 28542

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.
