# Paper bot check-in (2026-12-29 00:47 UTC)

> PAPER ONLY. Fills = live Jupiter quotes (worse of two, 2 s apart) + measured costs (COST_FACTORS.md).

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 1543 / 253 / 21 | 1543 | 22% | +0.2968 | -0.2070 | **-0.0940** | -145.0885 | 13.738 (top-ups 139.42) | -146.046 | 0 | 0 |
| `m1_random` | 1582 / 192 / 129 | 1580 | 23% | +0.2966 | -0.2076 | **-0.0905** | -142.9344 | 14.926 (top-ups 138.12) | -143.354 | 2 | 0 |

- Exit reasons: {'take_profit': 700, 'stop_loss': 1998, 'no_volume_15m': 424, 'max_hold_60m': 1}
- Sells priced by the verified curve formula because Jupiter had no route: 1566
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +3.665, m1_random +8.518
- Circuit breakers fired: 137
- Stream gaps logged: 148367

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.

## Since amendment B2 (2026-11-24 00:00 UTC, exits from the price paid) — the comparison that counts now

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 561 / 81 / 0 | 561 | 21% | +0.3377 | -0.1935 | **-0.0799** | -44.8168 | 13.738 (top-ups 139.42) | -46.868 | 0 | 0 |
| `m1_random` | 584 / 82 / 14 | 582 | 21% | +0.3825 | -0.1980 | **-0.0753** | -43.8407 | 14.926 (top-ups 138.12) | -43.830 | 2 | 0 |

- Exit reasons: {'stop_loss': 708, 'take_profit': 212, 'no_volume_15m': 223}
- Sells priced by the verified curve formula because Jupiter had no route: 726
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +0.779, m1_random +1.892
- Circuit breakers fired: 41
- Stream gaps logged: 44403

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.
