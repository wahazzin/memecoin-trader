# Paper bot check-in (2026-12-30 00:23 UTC)

> PAPER ONLY. Fills = live Jupiter quotes (worse of two, 2 s apart) + measured costs (COST_FACTORS.md).

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 1575 / 257 / 21 | 1575 | 22% | +0.2972 | -0.2062 | **-0.0937** | -147.5823 | 11.233 (top-ups 139.42) | -148.555 | 0 | 0 |
| `m1_random` | 1684 / 200 / 129 | 1683 | 23% | +0.3126 | -0.2054 | **-0.0847** | -142.6158 | 16.018 (top-ups 138.12) | -144.000 | 1 | 0 |

- Exit reasons: {'take_profit': 720, 'stop_loss': 2086, 'no_volume_15m': 451, 'max_hold_60m': 1}
- Sells priced by the verified curve formula because Jupiter had no route: 1653
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +3.714, m1_random +8.707
- Circuit breakers fired: 139
- Stream gaps logged: 153726

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.

## Since amendment B2 (2026-11-24 00:00 UTC, exits from the price paid) — the comparison that counts now

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 593 / 85 / 0 | 593 | 21% | +0.3371 | -0.1923 | **-0.0798** | -47.3106 | 11.233 (top-ups 139.42) | -49.377 | 0 | 0 |
| `m1_random` | 686 / 90 / 14 | 685 | 22% | +0.4104 | -0.1942 | **-0.0635** | -43.5220 | 16.018 (top-ups 138.12) | -44.476 | 1 | 0 |

- Exit reasons: {'stop_loss': 796, 'take_profit': 232, 'no_volume_15m': 250}
- Sells priced by the verified curve formula because Jupiter had no route: 813
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +0.828, m1_random +2.080
- Circuit breakers fired: 43
- Stream gaps logged: 49762

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.
