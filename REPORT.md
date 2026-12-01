# Paper bot check-in (2026-12-01 00:27 UTC)

> PAPER ONLY. Fills = live Jupiter quotes (worse of two, 2 s apart) + measured costs (COST_FACTORS.md).

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 1206 / 202 / 21 | 1204 | 23% | +0.2790 | -0.2096 | **-0.0972** | -117.0203 | 14.240 (top-ups 111.78) | -117.902 | 2 | 0 |
| `m1_random` | 1212 / 139 / 119 | 1210 | 24% | +0.2723 | -0.2083 | **-0.0935** | -113.1618 | 16.862 (top-ups 110.33) | -113.853 | 2 | 0 |

- Exit reasons: {'take_profit': 586, 'stop_loss': 1551, 'no_volume_15m': 276, 'max_hold_60m': 1}
- Sells priced by the verified curve formula because Jupiter had no route: 1087
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +3.386, m1_random +7.315
- Circuit breakers fired: 111
- Stream gaps logged: 125894

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.

## Since amendment B2 (2026-11-24 00:00 UTC, exits from the price paid) — the comparison that counts now

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 224 / 30 / 0 | 222 | 23% | +0.2967 | -0.1864 | **-0.0754** | -16.7486 | 14.240 (top-ups 111.78) | -18.724 | 2 | 0 |
| `m1_random` | 214 / 29 / 4 | 212 | 21% | +0.3757 | -0.1855 | **-0.0664** | -14.0681 | 16.862 (top-ups 110.33) | -14.329 | 2 | 0 |

- Exit reasons: {'stop_loss': 261, 'take_profit': 98, 'no_volume_15m': 75}
- Sells priced by the verified curve formula because Jupiter had no route: 247
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +0.500, m1_random +0.688
- Circuit breakers fired: 15
- Stream gaps logged: 21930

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.
