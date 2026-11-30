# Paper bot check-in (2026-11-30 00:09 UTC)

> PAPER ONLY. Fills = live Jupiter quotes (worse of two, 2 s apart) + measured costs (COST_FACTORS.md).

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 1170 / 198 / 21 | 1168 | 23% | +0.2812 | -0.2118 | **-0.0970** | -113.3193 | 18.313 (top-ups 111.78) | -113.829 | 2 | 0 |
| `m1_random` | 1128 / 128 / 119 | 1127 | 24% | +0.2568 | -0.2097 | **-0.0980** | -110.4166 | 19.575 (top-ups 110.33) | -110.908 | 1 | 0 |

- Exit reasons: {'take_profit': 563, 'stop_loss': 1481, 'no_volume_15m': 250, 'max_hold_60m': 1}
- Sells priced by the verified curve formula because Jupiter had no route: 1014
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +3.381, m1_random +7.151
- Circuit breakers fired: 108
- Stream gaps logged: 122210

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.

## Since amendment B2 (2026-11-24 00:00 UTC, exits from the price paid) — the comparison that counts now

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 188 / 26 / 0 | 186 | 25% | +0.3114 | -0.1955 | **-0.0701** | -13.0477 | 18.313 (top-ups 111.78) | -14.651 | 2 | 0 |
| `m1_random` | 130 / 18 / 4 | 129 | 20% | +0.2899 | -0.1831 | **-0.0878** | -11.3229 | 19.575 (top-ups 110.33) | -11.384 | 1 | 0 |

- Exit reasons: {'stop_loss': 191, 'take_profit': 75, 'no_volume_15m': 49}
- Sells priced by the verified curve formula because Jupiter had no route: 174
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +0.495, m1_random +0.525
- Circuit breakers fired: 12
- Stream gaps logged: 18246

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.
