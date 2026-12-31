# Paper bot check-in (2026-12-31 00:11 UTC)

> PAPER ONLY. Fills = live Jupiter quotes (worse of two, 2 s apart) + measured costs (COST_FACTORS.md).

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 1596 / 259 / 21 | 1586 | 23% | +0.2978 | -0.2067 | **-0.0931** | -147.6892 | 11.108 (top-ups 139.42) | -148.953 | 10 | 0 |
| `m1_random` | 1723 / 212 / 129 | 1720 | 23% | +0.3122 | -0.2054 | **-0.0847** | -145.7082 | 12.321 (top-ups 138.12) | -146.333 | 3 | 0 |

- Exit reasons: {'take_profit': 733, 'stop_loss': 2115, 'no_volume_15m': 457, 'max_hold_60m': 1}
- Sells priced by the verified curve formula because Jupiter had no route: 1685
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +3.771, m1_random +8.844
- Circuit breakers fired: 140
- Stream gaps logged: 161343

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.

## Since amendment B2 (2026-11-24 00:00 UTC, exits from the price paid) — the comparison that counts now

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 614 / 87 / 0 | 604 | 22% | +0.3371 | -0.1936 | **-0.0785** | -47.4175 | 11.108 (top-ups 139.42) | -49.776 | 10 | 0 |
| `m1_random` | 725 / 102 / 14 | 722 | 22% | +0.4037 | -0.1947 | **-0.0646** | -46.6145 | 12.321 (top-ups 138.12) | -46.809 | 3 | 0 |

- Exit reasons: {'stop_loss': 825, 'take_profit': 245, 'no_volume_15m': 256}
- Sells priced by the verified curve formula because Jupiter had no route: 845
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +0.885, m1_random +2.217
- Circuit breakers fired: 44
- Stream gaps logged: 57379

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.
