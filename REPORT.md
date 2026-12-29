# Paper bot check-in (2026-12-29 01:08 UTC)

> PAPER ONLY. Fills = live Jupiter quotes (worse of two, 2 s apart) + measured costs (COST_FACTORS.md).

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 1543 / 253 / 21 | 1543 | 22% | +0.2968 | -0.2070 | **-0.0940** | -145.0885 | 13.740 (top-ups 139.42) | -146.046 | 0 | 0 |
| `m1_random` | 1591 / 193 / 129 | 1589 | 23% | +0.3080 | -0.2069 | **-0.0870** | -138.2236 | 19.379 (top-ups 138.12) | -143.354 | 2 | 0 |

- Exit reasons: {'take_profit': 703, 'stop_loss': 2002, 'no_volume_15m': 426, 'max_hold_60m': 1}
- Sells priced by the verified curve formula because Jupiter had no route: 1574
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +3.665, m1_random +8.518
- Circuit breakers fired: 137
- Stream gaps logged: 148421

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.

## Since amendment B2 (2026-11-24 00:00 UTC, exits from the price paid) — the comparison that counts now

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 561 / 81 / 0 | 561 | 21% | +0.3377 | -0.1935 | **-0.0799** | -44.8168 | 13.740 (top-ups 139.42) | -46.868 | 0 | 0 |
| `m1_random` | 593 / 83 / 14 | 591 | 21% | +0.4139 | -0.1963 | **-0.0662** | -39.1299 | 19.379 (top-ups 138.12) | -43.830 | 2 | 0 |

- Exit reasons: {'stop_loss': 712, 'take_profit': 215, 'no_volume_15m': 225}
- Sells priced by the verified curve formula because Jupiter had no route: 734
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +0.779, m1_random +1.892
- Circuit breakers fired: 41
- Stream gaps logged: 44457

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.
