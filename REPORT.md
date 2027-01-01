# Paper bot check-in (2027-01-01 00:10 UTC)

> PAPER ONLY. Fills = live Jupiter quotes (worse of two, 2 s apart) + measured costs (COST_FACTORS.md).

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 1623 / 267 / 21 | 1622 | 23% | +0.2959 | -0.2058 | **-0.0929** | -150.6952 | 8.078 (top-ups 139.42) | -151.703 | 1 | 0 |
| `m1_random` | 1746 / 213 / 129 | 1746 | 23% | +0.3104 | -0.2055 | **-0.0852** | -148.8000 | 8.949 (top-ups 138.12) | -149.331 | 0 | 0 |

- Exit reasons: {'take_profit': 745, 'stop_loss': 2146, 'no_volume_15m': 476, 'max_hold_60m': 1}
- Sells priced by the verified curve formula because Jupiter had no route: 1731
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +3.840, m1_random +8.852
- Circuit breakers fired: 143
- Stream gaps logged: 170723

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.

## Since amendment B2 (2026-11-24 00:00 UTC, exits from the price paid) — the comparison that counts now

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 641 / 95 / 0 | 640 | 22% | +0.3299 | -0.1922 | **-0.0788** | -50.4235 | 8.078 (top-ups 139.42) | -52.526 | 1 | 0 |
| `m1_random` | 748 / 103 / 14 | 748 | 22% | +0.3960 | -0.1953 | **-0.0665** | -49.7062 | 8.949 (top-ups 138.12) | -49.807 | 0 | 0 |

- Exit reasons: {'stop_loss': 856, 'take_profit': 257, 'no_volume_15m': 275}
- Sells priced by the verified curve formula because Jupiter had no route: 891
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +0.954, m1_random +2.225
- Circuit breakers fired: 47
- Stream gaps logged: 66759

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.
