# Paper bot check-in (2026-12-25 00:04 UTC)

> PAPER ONLY. Fills = live Jupiter quotes (worse of two, 2 s apart) + measured costs (COST_FACTORS.md).

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 1440 / 236 / 21 | 1431 | 23% | +0.2953 | -0.2075 | **-0.0944** | -135.0614 | 11.096 (top-ups 125.99) | -135.258 | 9 | 0 |
| `m1_random` | 1471 / 176 / 129 | 1470 | 24% | +0.2922 | -0.2089 | **-0.0900** | -132.2336 | 11.739 (top-ups 124.80) | -133.218 | 1 | 0 |

- Exit reasons: {'take_profit': 669, 'stop_loss': 1859, 'no_volume_15m': 372, 'max_hold_60m': 1}
- Sells priced by the verified curve formula because Jupiter had no route: 1412
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +3.641, m1_random +8.341
- Circuit breakers fired: 128
- Stream gaps logged: 135153

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.

## Since amendment B2 (2026-11-24 00:00 UTC, exits from the price paid) — the comparison that counts now

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 458 / 64 / 0 | 449 | 21% | +0.3430 | -0.1918 | **-0.0775** | -34.7897 | 11.096 (top-ups 125.99) | -36.080 | 9 | 0 |
| `m1_random` | 473 / 66 / 14 | 472 | 22% | +0.3828 | -0.1998 | **-0.0702** | -33.1398 | 11.739 (top-ups 124.80) | -33.694 | 1 | 0 |

- Exit reasons: {'stop_loss': 569, 'take_profit': 181, 'no_volume_15m': 171}
- Sells priced by the verified curve formula because Jupiter had no route: 572
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +0.755, m1_random +1.715
- Circuit breakers fired: 32
- Stream gaps logged: 31189

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.
