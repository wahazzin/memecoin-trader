# Paper bot check-in (2026-11-30 00:14 UTC)

> PAPER ONLY. Fills = live Jupiter quotes (worse of two, 2 s apart) + measured costs (COST_FACTORS.md).

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 1179 / 198 / 21 | 1175 | 23% | +0.2805 | -0.2116 | **-0.0969** | -113.8145 | 17.412 (top-ups 111.78) | -114.731 | 4 | 0 |
| `m1_random` | 1130 / 128 / 119 | 1127 | 24% | +0.2568 | -0.2097 | **-0.0980** | -110.4166 | 19.739 (top-ups 110.33) | -110.908 | 3 | 0 |

- Exit reasons: {'take_profit': 567, 'stop_loss': 1484, 'no_volume_15m': 250, 'max_hold_60m': 1}
- Sells priced by the verified curve formula because Jupiter had no route: 1020
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +3.381, m1_random +7.151
- Circuit breakers fired: 108
- Stream gaps logged: 122212

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.

## Since amendment B2 (2026-11-24 00:00 UTC, exits from the price paid) — the comparison that counts now

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 197 / 26 / 0 | 193 | 25% | +0.3065 | -0.1949 | **-0.0702** | -13.5428 | 17.412 (top-ups 111.78) | -15.553 | 4 | 0 |
| `m1_random` | 132 / 18 / 4 | 129 | 20% | +0.2899 | -0.1831 | **-0.0878** | -11.3229 | 19.739 (top-ups 110.33) | -11.384 | 3 | 0 |

- Exit reasons: {'stop_loss': 194, 'take_profit': 79, 'no_volume_15m': 49}
- Sells priced by the verified curve formula because Jupiter had no route: 180
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +0.495, m1_random +0.525
- Circuit breakers fired: 12
- Stream gaps logged: 18248

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.
