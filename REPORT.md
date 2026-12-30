# Paper bot check-in (2026-12-30 00:12 UTC)

> PAPER ONLY. Fills = live Jupiter quotes (worse of two, 2 s apart) + measured costs (COST_FACTORS.md).

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 1575 / 257 / 21 | 1570 | 22% | +0.2972 | -0.2069 | **-0.0939** | -147.3884 | 11.227 (top-ups 139.42) | -148.555 | 5 | 0 |
| `m1_random` | 1680 / 200 / 129 | 1679 | 23% | +0.3126 | -0.2052 | **-0.0843** | -141.6167 | 16.223 (top-ups 138.12) | -144.000 | 1 | 0 |

- Exit reasons: {'take_profit': 719, 'stop_loss': 2083, 'no_volume_15m': 446, 'max_hold_60m': 1}
- Sells priced by the verified curve formula because Jupiter had no route: 1646
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +3.714, m1_random +8.706
- Circuit breakers fired: 139
- Stream gaps logged: 153693

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.

## Since amendment B2 (2026-11-24 00:00 UTC, exits from the price paid) — the comparison that counts now

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 593 / 85 / 0 | 588 | 21% | +0.3371 | -0.1939 | **-0.0801** | -47.1167 | 11.227 (top-ups 139.42) | -49.377 | 5 | 0 |
| `m1_random` | 682 / 90 / 14 | 681 | 22% | +0.4104 | -0.1937 | **-0.0624** | -42.5229 | 16.223 (top-ups 138.12) | -44.476 | 1 | 0 |

- Exit reasons: {'stop_loss': 793, 'take_profit': 231, 'no_volume_15m': 245}
- Sells priced by the verified curve formula because Jupiter had no route: 806
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +0.828, m1_random +2.079
- Circuit breakers fired: 43
- Stream gaps logged: 49729

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.
