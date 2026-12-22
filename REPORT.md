# Paper bot check-in (2026-12-22 17:40 UTC)

> PAPER ONLY. Fills = live Jupiter quotes (worse of two, 2 s apart) + measured costs (COST_FACTORS.md).

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 1329 / 224 / 21 | 1326 | 23% | +0.2912 | -0.2066 | **-0.0940** | -124.6003 | 20.766 (top-ups 125.99) | -126.358 | 3 | 0 |
| `m1_random` | 1367 / 155 / 128 | 1366 | 24% | +0.2878 | -0.2092 | **-0.0913** | -124.7568 | 19.629 (top-ups 124.80) | -125.325 | 1 | 0 |

- Exit reasons: {'take_profit': 629, 'stop_loss': 1724, 'no_volume_15m': 338, 'max_hold_60m': 1}
- Sells priced by the verified curve formula because Jupiter had no route: 1271
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +3.590, m1_random +8.002
- Circuit breakers fired: 122
- Stream gaps logged: 132533

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.

## Since amendment B2 (2026-11-24 00:00 UTC, exits from the price paid) — the comparison that counts now

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 347 / 52 / 0 | 344 | 22% | +0.3406 | -0.1835 | **-0.0707** | -24.3286 | 20.766 (top-ups 125.99) | -27.180 | 3 | 0 |
| `m1_random` | 369 / 45 / 13 | 368 | 22% | +0.3929 | -0.1983 | **-0.0697** | -25.6631 | 19.629 (top-ups 124.80) | -25.801 | 1 | 0 |

- Exit reasons: {'stop_loss': 434, 'take_profit': 141, 'no_volume_15m': 137}
- Sells priced by the verified curve formula because Jupiter had no route: 431
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +0.704, m1_random +1.376
- Circuit breakers fired: 26
- Stream gaps logged: 28569

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.
