# Paper bot check-in (2026-12-06 00:25 UTC)

> PAPER ONLY. Fills = live Jupiter quotes (worse of two, 2 s apart) + measured costs (COST_FACTORS.md).

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 1323 / 221 / 21 | 1323 | 23% | +0.2885 | -0.2068 | **-0.0948** | -125.4803 | 5.784 (top-ups 111.78) | -126.358 | 0 | 0 |
| `m1_random` | 1351 / 154 / 127 | 1349 | 24% | +0.2851 | -0.2089 | **-0.0917** | -123.7563 | 6.446 (top-ups 110.33) | -124.037 | 2 | 0 |

- Exit reasons: {'take_profit': 625, 'stop_loss': 1711, 'no_volume_15m': 335, 'max_hold_60m': 1}
- Sells priced by the verified curve formula because Jupiter had no route: 1257
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +3.590, m1_random +7.890
- Circuit breakers fired: 121
- Stream gaps logged: 132506

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.

## Since amendment B2 (2026-11-24 00:00 UTC, exits from the price paid) — the comparison that counts now

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 341 / 49 / 0 | 341 | 21% | +0.3302 | -0.1840 | **-0.0739** | -25.2086 | 5.788 (top-ups 111.78) | -27.180 | 0 | 0 |
| `m1_random` | 353 / 44 / 12 | 351 | 22% | +0.3875 | -0.1968 | **-0.0703** | -24.6626 | 6.063 (top-ups 110.33) | -24.896 | 2 | 0 |

- Exit reasons: {'stop_loss': 421, 'take_profit': 137, 'no_volume_15m': 134}
- Sells priced by the verified curve formula because Jupiter had no route: 417
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +0.704, m1_random +1.263
- Circuit breakers fired: 25
- Stream gaps logged: 28542

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.
