# Paper bot check-in (2026-12-31 06:13 UTC)

> PAPER ONLY. Fills = live Jupiter quotes (worse of two, 2 s apart) + measured costs (COST_FACTORS.md).

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 1614 / 265 / 21 | 1614 | 22% | +0.2962 | -0.2053 | **-0.0925** | -149.2857 | 9.520 (top-ups 139.42) | -150.268 | 0 | 0 |
| `m1_random` | 1741 / 212 / 129 | 1741 | 23% | +0.3104 | -0.2052 | **-0.0847** | -147.4388 | 10.162 (top-ups 138.12) | -148.121 | 0 | 0 |

- Exit reasons: {'take_profit': 744, 'stop_loss': 2134, 'no_volume_15m': 476, 'max_hold_60m': 1}
- Sells priced by the verified curve formula because Jupiter had no route: 1724
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +3.840, m1_random +8.852
- Circuit breakers fired: 142
- Stream gaps logged: 164196

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.

## Since amendment B2 (2026-11-24 00:00 UTC, exits from the price paid) — the comparison that counts now

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 632 / 93 / 0 | 632 | 22% | +0.3311 | -0.1907 | **-0.0776** | -49.0140 | 9.520 (top-ups 139.42) | -51.091 | 0 | 0 |
| `m1_random` | 743 / 102 / 14 | 743 | 22% | +0.3960 | -0.1946 | **-0.0651** | -48.3451 | 10.162 (top-ups 138.12) | -48.597 | 0 | 0 |

- Exit reasons: {'stop_loss': 844, 'take_profit': 256, 'no_volume_15m': 275}
- Sells priced by the verified curve formula because Jupiter had no route: 884
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +0.954, m1_random +2.225
- Circuit breakers fired: 46
- Stream gaps logged: 60232

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.
