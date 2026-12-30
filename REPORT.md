# Paper bot check-in (2026-12-30 00:18 UTC)

> PAPER ONLY. Fills = live Jupiter quotes (worse of two, 2 s apart) + measured costs (COST_FACTORS.md).

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 1575 / 257 / 21 | 1571 | 22% | +0.2972 | -0.2068 | **-0.0939** | -147.4626 | 11.227 (top-ups 139.42) | -148.555 | 4 | 0 |
| `m1_random` | 1682 / 200 / 129 | 1681 | 23% | +0.3126 | -0.2053 | **-0.0845** | -142.0833 | 15.741 (top-ups 138.12) | -144.000 | 1 | 0 |

- Exit reasons: {'take_profit': 719, 'stop_loss': 2085, 'no_volume_15m': 447, 'max_hold_60m': 1}
- Sells priced by the verified curve formula because Jupiter had no route: 1648
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +3.714, m1_random +8.706
- Circuit breakers fired: 139
- Stream gaps logged: 153710

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.

## Since amendment B2 (2026-11-24 00:00 UTC, exits from the price paid) — the comparison that counts now

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 593 / 85 / 0 | 589 | 21% | +0.3371 | -0.1937 | **-0.0801** | -47.1909 | 11.227 (top-ups 139.42) | -49.377 | 4 | 0 |
| `m1_random` | 684 / 90 / 14 | 683 | 22% | +0.4104 | -0.1939 | **-0.0629** | -42.9896 | 15.741 (top-ups 138.12) | -44.476 | 1 | 0 |

- Exit reasons: {'stop_loss': 795, 'take_profit': 231, 'no_volume_15m': 246}
- Sells priced by the verified curve formula because Jupiter had no route: 808
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +0.828, m1_random +2.079
- Circuit breakers fired: 43
- Stream gaps logged: 49746

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.
