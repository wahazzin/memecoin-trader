# Paper bot check-in (2026-12-29 03:44 UTC)

> PAPER ONLY. Fills = live Jupiter quotes (worse of two, 2 s apart) + measured costs (COST_FACTORS.md).

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 1543 / 253 / 21 | 1543 | 22% | +0.2968 | -0.2070 | **-0.0940** | -145.0885 | 13.740 (top-ups 139.42) | -146.046 | 0 | 0 |
| `m1_random` | 1663 / 199 / 129 | 1661 | 23% | +0.3096 | -0.2053 | **-0.0856** | -142.2400 | 15.540 (top-ups 138.12) | -143.373 | 2 | 0 |

- Exit reasons: {'take_profit': 713, 'stop_loss': 2049, 'no_volume_15m': 441, 'max_hold_60m': 1}
- Sells priced by the verified curve formula because Jupiter had no route: 1615
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +3.665, m1_random +8.671
- Circuit breakers fired: 137
- Stream gaps logged: 148595

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.

## Since amendment B2 (2026-11-24 00:00 UTC, exits from the price paid) — the comparison that counts now

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 561 / 81 / 0 | 561 | 21% | +0.3377 | -0.1935 | **-0.0799** | -44.8168 | 13.740 (top-ups 139.42) | -46.868 | 0 | 0 |
| `m1_random` | 665 / 89 / 14 | 663 | 21% | +0.4063 | -0.1936 | **-0.0651** | -43.1462 | 15.540 (top-ups 138.12) | -43.849 | 2 | 0 |

- Exit reasons: {'stop_loss': 759, 'take_profit': 225, 'no_volume_15m': 240}
- Sells priced by the verified curve formula because Jupiter had no route: 775
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +0.779, m1_random +2.044
- Circuit breakers fired: 41
- Stream gaps logged: 44631

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.
