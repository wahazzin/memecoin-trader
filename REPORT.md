# Paper bot check-in (2026-12-26 00:28 UTC)

> PAPER ONLY. Fills = live Jupiter quotes (worse of two, 2 s apart) + measured costs (COST_FACTORS.md).

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 1449 / 238 / 21 | 1449 | 22% | +0.2953 | -0.2065 | **-0.0950** | -137.6031 | 7.829 (top-ups 125.99) | -138.574 | 0 | 0 |
| `m1_random` | 1506 / 182 / 129 | 1506 | 24% | +0.2917 | -0.2082 | **-0.0903** | -136.0653 | 8.357 (top-ups 124.80) | -136.603 | 0 | 0 |

- Exit reasons: {'take_profit': 676, 'stop_loss': 1888, 'no_volume_15m': 390, 'max_hold_60m': 1}
- Sells priced by the verified curve formula because Jupiter had no route: 1451
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +3.643, m1_random +8.422
- Circuit breakers fired: 131
- Stream gaps logged: 136954

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.

## Since amendment B2 (2026-11-24 00:00 UTC, exits from the price paid) — the comparison that counts now

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 467 / 66 / 0 | 467 | 21% | +0.3430 | -0.1894 | **-0.0799** | -37.3314 | 7.829 (top-ups 125.99) | -39.396 | 0 | 0 |
| `m1_random` | 508 / 72 / 14 | 508 | 22% | +0.3763 | -0.1983 | **-0.0728** | -36.9715 | 8.357 (top-ups 124.80) | -37.079 | 0 | 0 |

- Exit reasons: {'stop_loss': 598, 'take_profit': 188, 'no_volume_15m': 189}
- Sells priced by the verified curve formula because Jupiter had no route: 611
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +0.757, m1_random +1.796
- Circuit breakers fired: 35
- Stream gaps logged: 32990

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.
