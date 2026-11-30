# Paper bot check-in (2026-11-30 01:44 UTC)

> PAPER ONLY. Fills = live Jupiter quotes (worse of two, 2 s apart) + measured costs (COST_FACTORS.md).

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 1182 / 199 / 21 | 1182 | 23% | +0.2805 | -0.2108 | **-0.0969** | -114.5528 | 16.767 (top-ups 111.78) | -115.385 | 0 | 0 |
| `m1_random` | 1159 / 131 / 119 | 1159 | 24% | +0.2668 | -0.2087 | **-0.0955** | -110.6722 | 19.335 (top-ups 110.33) | -112.059 | 0 | 0 |

- Exit reasons: {'take_profit': 572, 'stop_loss': 1505, 'no_volume_15m': 263, 'max_hold_60m': 1}
- Sells priced by the verified curve formula because Jupiter had no route: 1044
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +3.381, m1_random +7.178
- Circuit breakers fired: 109
- Stream gaps logged: 122259

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.

## Since amendment B2 (2026-11-24 00:00 UTC, exits from the price paid) — the comparison that counts now

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 200 / 27 / 0 | 200 | 24% | +0.3065 | -0.1907 | **-0.0714** | -14.2811 | 16.767 (top-ups 111.78) | -16.208 | 0 | 0 |
| `m1_random` | 161 / 21 / 4 | 161 | 20% | +0.3696 | -0.1814 | **-0.0719** | -11.5784 | 19.335 (top-ups 110.33) | -12.535 | 0 | 0 |

- Exit reasons: {'stop_loss': 215, 'take_profit': 84, 'no_volume_15m': 62}
- Sells priced by the verified curve formula because Jupiter had no route: 204
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +0.495, m1_random +0.552
- Circuit breakers fired: 13
- Stream gaps logged: 18295

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.
