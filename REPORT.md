# Paper bot check-in (2026-12-25 00:36 UTC)

> PAPER ONLY. Fills = live Jupiter quotes (worse of two, 2 s apart) + measured costs (COST_FACTORS.md).

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 1440 / 236 / 21 | 1440 | 22% | +0.2953 | -0.2065 | **-0.0943** | -135.8010 | 9.634 (top-ups 125.99) | -136.733 | 0 | 0 |
| `m1_random` | 1486 / 178 / 129 | 1482 | 24% | +0.2922 | -0.2088 | **-0.0905** | -134.1219 | 10.485 (top-ups 124.80) | -134.469 | 4 | 0 |

- Exit reasons: {'take_profit': 671, 'stop_loss': 1869, 'no_volume_15m': 381, 'max_hold_60m': 1}
- Sells priced by the verified curve formula because Jupiter had no route: 1426
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +3.643, m1_random +8.385
- Circuit breakers fired: 129
- Stream gaps logged: 135190

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.

## Since amendment B2 (2026-11-24 00:00 UTC, exits from the price paid) — the comparison that counts now

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 458 / 64 / 0 | 458 | 21% | +0.3430 | -0.1891 | **-0.0776** | -35.5293 | 9.634 (top-ups 125.99) | -37.555 | 0 | 0 |
| `m1_random` | 488 / 68 / 14 | 484 | 22% | +0.3817 | -0.1997 | **-0.0724** | -35.0282 | 10.485 (top-ups 124.80) | -34.945 | 4 | 0 |

- Exit reasons: {'stop_loss': 579, 'take_profit': 183, 'no_volume_15m': 180}
- Sells priced by the verified curve formula because Jupiter had no route: 586
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +0.757, m1_random +1.758
- Circuit breakers fired: 33
- Stream gaps logged: 31226

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.
