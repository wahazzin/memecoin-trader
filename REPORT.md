# Paper bot check-in (2027-01-01 00:04 UTC)

> PAPER ONLY. Fills = live Jupiter quotes (worse of two, 2 s apart) + measured costs (COST_FACTORS.md).

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 1623 / 267 / 21 | 1622 | 23% | +0.2959 | -0.2058 | **-0.0929** | -150.6952 | 8.898 (top-ups 139.42) | -150.883 | 1 | 0 |
| `m1_random` | 1745 / 213 / 129 | 1744 | 23% | +0.3104 | -0.2054 | **-0.0850** | -148.2203 | 10.160 (top-ups 138.12) | -148.121 | 1 | 0 |

- Exit reasons: {'take_profit': 745, 'stop_loss': 2144, 'no_volume_15m': 476, 'max_hold_60m': 1}
- Sells priced by the verified curve formula because Jupiter had no route: 1729
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +3.840, m1_random +8.852
- Circuit breakers fired: 143
- Stream gaps logged: 170693

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.

## Since amendment B2 (2026-11-24 00:00 UTC, exits from the price paid) — the comparison that counts now

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 641 / 95 / 0 | 640 | 22% | +0.3299 | -0.1922 | **-0.0788** | -50.4235 | 8.898 (top-ups 139.42) | -51.706 | 1 | 0 |
| `m1_random` | 747 / 103 / 14 | 746 | 22% | +0.3960 | -0.1950 | **-0.0659** | -49.1265 | 10.160 (top-ups 138.12) | -48.597 | 1 | 0 |

- Exit reasons: {'stop_loss': 854, 'take_profit': 257, 'no_volume_15m': 275}
- Sells priced by the verified curve formula because Jupiter had no route: 889
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +0.954, m1_random +2.225
- Circuit breakers fired: 47
- Stream gaps logged: 66729

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.
