# Paper bot check-in (2026-12-30 00:07 UTC)

> PAPER ONLY. Fills = live Jupiter quotes (worse of two, 2 s apart) + measured costs (COST_FACTORS.md).

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 1572 / 257 / 21 | 1565 | 22% | +0.2972 | -0.2072 | **-0.0937** | -146.6620 | 11.725 (top-ups 139.42) | -148.057 | 6 | 0 |
| `m1_random` | 1677 / 200 / 129 | 1677 | 23% | +0.3089 | -0.2052 | **-0.0854** | -143.1433 | 14.783 (top-ups 138.12) | -144.000 | 0 | 0 |

- Exit reasons: {'take_profit': 717, 'stop_loss': 2078, 'no_volume_15m': 446, 'max_hold_60m': 1}
- Sells priced by the verified curve formula because Jupiter had no route: 1641
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +3.714, m1_random +8.706
- Circuit breakers fired: 138
- Stream gaps logged: 153673

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.

## Since amendment B2 (2026-11-24 00:00 UTC, exits from the price paid) — the comparison that counts now

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 590 / 85 / 0 | 584 | 22% | +0.3371 | -0.1941 | **-0.0795** | -46.4103 | 11.725 (top-ups 139.42) | -48.879 | 6 | 0 |
| `m1_random` | 679 / 90 / 14 | 679 | 22% | +0.4014 | -0.1937 | **-0.0649** | -44.0495 | 14.783 (top-ups 138.12) | -44.476 | 0 | 0 |

- Exit reasons: {'stop_loss': 789, 'take_profit': 229, 'no_volume_15m': 245}
- Sells priced by the verified curve formula because Jupiter had no route: 802
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +0.828, m1_random +2.079
- Circuit breakers fired: 42
- Stream gaps logged: 49709

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.
