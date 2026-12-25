# Paper bot check-in (2026-12-25 00:20 UTC)

> PAPER ONLY. Fills = live Jupiter quotes (worse of two, 2 s apart) + measured costs (COST_FACTORS.md).

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 1440 / 236 / 21 | 1435 | 22% | +0.2953 | -0.2073 | **-0.0945** | -135.6467 | 9.624 (top-ups 125.99) | -136.733 | 5 | 0 |
| `m1_random` | 1474 / 177 / 129 | 1473 | 24% | +0.2922 | -0.2088 | **-0.0901** | -132.6626 | 11.615 (top-ups 124.80) | -133.339 | 1 | 0 |

- Exit reasons: {'take_profit': 670, 'stop_loss': 1862, 'no_volume_15m': 375, 'max_hold_60m': 1}
- Sells priced by the verified curve formula because Jupiter had no route: 1417
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +3.643, m1_random +8.363
- Circuit breakers fired: 129
- Stream gaps logged: 135190

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.

## Since amendment B2 (2026-11-24 00:00 UTC, exits from the price paid) — the comparison that counts now

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 458 / 64 / 0 | 453 | 21% | +0.3430 | -0.1913 | **-0.0781** | -35.3750 | 9.624 (top-ups 125.99) | -37.555 | 5 | 0 |
| `m1_random` | 476 / 67 / 14 | 475 | 22% | +0.3828 | -0.1994 | **-0.0707** | -33.5689 | 11.615 (top-ups 124.80) | -33.815 | 1 | 0 |

- Exit reasons: {'stop_loss': 572, 'take_profit': 182, 'no_volume_15m': 174}
- Sells priced by the verified curve formula because Jupiter had no route: 577
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +0.757, m1_random +1.737
- Circuit breakers fired: 33
- Stream gaps logged: 31226

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.
