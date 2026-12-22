# Paper bot check-in (2026-12-22 17:56 UTC)

> PAPER ONLY. Fills = live Jupiter quotes (worse of two, 2 s apart) + measured costs (COST_FACTORS.md).

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 1367 / 229 / 21 | 1360 | 23% | +0.2933 | -0.2062 | **-0.0927** | -126.0526 | 19.510 (top-ups 125.99) | -126.844 | 7 | 0 |
| `m1_random` | 1371 / 156 / 128 | 1370 | 24% | +0.2878 | -0.2091 | **-0.0916** | -125.4904 | 18.898 (top-ups 124.80) | -126.056 | 1 | 0 |

- Exit reasons: {'take_profit': 641, 'stop_loss': 1746, 'no_volume_15m': 342, 'max_hold_60m': 1}
- Sells priced by the verified curve formula because Jupiter had no route: 1304
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +3.616, m1_random +8.002
- Circuit breakers fired: 122
- Stream gaps logged: 132570

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.

## Since amendment B2 (2026-11-24 00:00 UTC, exits from the price paid) — the comparison that counts now

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 385 / 57 / 0 | 378 | 22% | +0.3431 | -0.1839 | **-0.0682** | -25.7809 | 19.510 (top-ups 125.99) | -27.666 | 7 | 0 |
| `m1_random` | 373 / 46 / 13 | 372 | 22% | +0.3929 | -0.1981 | **-0.0710** | -26.3966 | 18.898 (top-ups 124.80) | -26.532 | 1 | 0 |

- Exit reasons: {'stop_loss': 456, 'take_profit': 153, 'no_volume_15m': 141}
- Sells priced by the verified curve formula because Jupiter had no route: 464
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +0.730, m1_random +1.376
- Circuit breakers fired: 26
- Stream gaps logged: 28607

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.
