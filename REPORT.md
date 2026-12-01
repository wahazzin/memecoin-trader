# Paper bot check-in (2026-12-01 00:22 UTC)

> PAPER ONLY. Fills = live Jupiter quotes (worse of two, 2 s apart) + measured costs (COST_FACTORS.md).

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 1206 / 202 / 21 | 1203 | 23% | +0.2790 | -0.2098 | **-0.0973** | -116.9973 | 14.439 (top-ups 111.78) | -117.703 | 3 | 0 |
| `m1_random` | 1211 / 139 / 119 | 1210 | 24% | +0.2723 | -0.2083 | **-0.0935** | -113.1618 | 16.862 (top-ups 110.33) | -113.853 | 1 | 0 |

- Exit reasons: {'take_profit': 586, 'stop_loss': 1551, 'no_volume_15m': 275, 'max_hold_60m': 1}
- Sells priced by the verified curve formula because Jupiter had no route: 1086
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +3.386, m1_random +7.315
- Circuit breakers fired: 111
- Stream gaps logged: 125863

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.

## Since amendment B2 (2026-11-24 00:00 UTC, exits from the price paid) — the comparison that counts now

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 224 / 30 / 0 | 221 | 23% | +0.2967 | -0.1874 | **-0.0757** | -16.7256 | 14.439 (top-ups 111.78) | -18.526 | 3 | 0 |
| `m1_random` | 213 / 29 / 4 | 212 | 21% | +0.3757 | -0.1855 | **-0.0664** | -14.0681 | 16.862 (top-ups 110.33) | -14.329 | 1 | 0 |

- Exit reasons: {'stop_loss': 261, 'take_profit': 98, 'no_volume_15m': 74}
- Sells priced by the verified curve formula because Jupiter had no route: 246
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +0.500, m1_random +0.688
- Circuit breakers fired: 15
- Stream gaps logged: 21899

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.
