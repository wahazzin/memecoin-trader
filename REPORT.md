# Paper bot check-in (2026-11-30 00:30 UTC)

> PAPER ONLY. Fills = live Jupiter quotes (worse of two, 2 s apart) + measured costs (COST_FACTORS.md).

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 1182 / 199 / 21 | 1181 | 23% | +0.2805 | -0.2109 | **-0.0969** | -114.4555 | 16.765 (top-ups 111.78) | -115.385 | 1 | 0 |
| `m1_random` | 1132 / 129 / 119 | 1132 | 24% | +0.2566 | -0.2097 | **-0.0981** | -111.0555 | 18.959 (top-ups 110.33) | -111.524 | 0 | 0 |

- Exit reasons: {'take_profit': 567, 'stop_loss': 1488, 'no_volume_15m': 257, 'max_hold_60m': 1}
- Sells priced by the verified curve formula because Jupiter had no route: 1030
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +3.381, m1_random +7.151
- Circuit breakers fired: 109
- Stream gaps logged: 122227

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.

## Since amendment B2 (2026-11-24 00:00 UTC, exits from the price paid) — the comparison that counts now

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 200 / 27 / 0 | 199 | 24% | +0.3065 | -0.1914 | **-0.0713** | -14.1838 | 16.765 (top-ups 111.78) | -16.208 | 1 | 0 |
| `m1_random` | 134 / 19 / 4 | 134 | 20% | +0.2863 | -0.1840 | **-0.0893** | -11.9617 | 18.959 (top-ups 110.33) | -12.000 | 0 | 0 |

- Exit reasons: {'stop_loss': 198, 'take_profit': 79, 'no_volume_15m': 56}
- Sells priced by the verified curve formula because Jupiter had no route: 190
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +0.495, m1_random +0.525
- Circuit breakers fired: 13
- Stream gaps logged: 18263

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.
