# Paper bot check-in (2026-12-31 00:26 UTC)

> PAPER ONLY. Fills = live Jupiter quotes (worse of two, 2 s apart) + measured costs (COST_FACTORS.md).

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 1609 / 264 / 21 | 1605 | 23% | +0.2970 | -0.2057 | **-0.0923** | -148.1661 | 10.498 (top-ups 139.42) | -149.283 | 4 | 0 |
| `m1_random` | 1727 / 212 / 129 | 1726 | 23% | +0.3105 | -0.2051 | **-0.0841** | -145.1825 | 12.187 (top-ups 138.12) | -146.450 | 1 | 0 |

- Exit reasons: {'take_profit': 740, 'stop_loss': 2124, 'no_volume_15m': 466, 'max_hold_60m': 1}
- Sells priced by the verified curve formula because Jupiter had no route: 1705
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +3.840, m1_random +8.844
- Circuit breakers fired: 140
- Stream gaps logged: 161494

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.

## Since amendment B2 (2026-11-24 00:00 UTC, exits from the price paid) — the comparison that counts now

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 627 / 92 / 0 | 623 | 22% | +0.3335 | -0.1915 | **-0.0769** | -47.8945 | 10.498 (top-ups 139.42) | -50.106 | 4 | 0 |
| `m1_random` | 729 / 102 / 14 | 728 | 22% | +0.3972 | -0.1941 | **-0.0633** | -46.0887 | 12.187 (top-ups 138.12) | -46.926 | 1 | 0 |

- Exit reasons: {'stop_loss': 834, 'take_profit': 252, 'no_volume_15m': 265}
- Sells priced by the verified curve formula because Jupiter had no route: 865
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +0.954, m1_random +2.217
- Circuit breakers fired: 44
- Stream gaps logged: 57530

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.
