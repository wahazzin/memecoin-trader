# Paper bot check-in (2026-12-30 01:11 UTC)

> PAPER ONLY. Fills = live Jupiter quotes (worse of two, 2 s apart) + measured costs (COST_FACTORS.md).

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 1575 / 257 / 21 | 1575 | 22% | +0.2972 | -0.2062 | **-0.0937** | -147.5823 | 11.237 (top-ups 139.42) | -148.555 | 0 | 0 |
| `m1_random` | 1699 / 207 / 129 | 1698 | 23% | +0.3129 | -0.2055 | **-0.0843** | -143.1667 | 14.499 (top-ups 138.12) | -144.000 | 1 | 0 |

- Exit reasons: {'take_profit': 724, 'stop_loss': 2095, 'no_volume_15m': 453, 'max_hold_60m': 1}
- Sells priced by the verified curve formula because Jupiter had no route: 1664
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +3.714, m1_random +8.750
- Circuit breakers fired: 139
- Stream gaps logged: 153797

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.

## Since amendment B2 (2026-11-24 00:00 UTC, exits from the price paid) — the comparison that counts now

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 593 / 85 / 0 | 593 | 21% | +0.3371 | -0.1923 | **-0.0798** | -47.3106 | 11.237 (top-ups 139.42) | -49.377 | 0 | 0 |
| `m1_random` | 701 / 97 / 14 | 700 | 22% | +0.4080 | -0.1947 | **-0.0630** | -44.0730 | 14.499 (top-ups 138.12) | -44.476 | 1 | 0 |

- Exit reasons: {'stop_loss': 805, 'take_profit': 236, 'no_volume_15m': 252}
- Sells priced by the verified curve formula because Jupiter had no route: 824
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +0.828, m1_random +2.123
- Circuit breakers fired: 43
- Stream gaps logged: 49833

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.
