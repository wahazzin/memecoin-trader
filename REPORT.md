# Paper bot check-in (2026-12-25 00:09 UTC)

> PAPER ONLY. Fills = live Jupiter quotes (worse of two, 2 s apart) + measured costs (COST_FACTORS.md).

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 1440 / 236 / 21 | 1432 | 22% | +0.2953 | -0.2078 | **-0.0947** | -135.5493 | 9.621 (top-ups 125.99) | -136.733 | 8 | 0 |
| `m1_random` | 1473 / 176 / 129 | 1472 | 24% | +0.2922 | -0.2088 | **-0.0900** | -132.4670 | 12.048 (top-ups 124.80) | -133.218 | 1 | 0 |

- Exit reasons: {'take_profit': 670, 'stop_loss': 1861, 'no_volume_15m': 372, 'max_hold_60m': 1}
- Sells priced by the verified curve formula because Jupiter had no route: 1413
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +3.643, m1_random +8.363
- Circuit breakers fired: 129
- Stream gaps logged: 135173

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.

## Since amendment B2 (2026-11-24 00:00 UTC, exits from the price paid) — the comparison that counts now

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 458 / 64 / 0 | 450 | 21% | +0.3430 | -0.1927 | **-0.0784** | -35.2776 | 9.621 (top-ups 125.99) | -37.555 | 8 | 0 |
| `m1_random` | 475 / 66 / 14 | 474 | 22% | +0.3828 | -0.1994 | **-0.0704** | -33.3732 | 12.048 (top-ups 124.80) | -33.694 | 1 | 0 |

- Exit reasons: {'stop_loss': 571, 'take_profit': 182, 'no_volume_15m': 171}
- Sells priced by the verified curve formula because Jupiter had no route: 573
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +0.757, m1_random +1.737
- Circuit breakers fired: 33
- Stream gaps logged: 31209

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.
