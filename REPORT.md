# Paper bot check-in (2026-11-30 02:42 UTC)

> PAPER ONLY. Fills = live Jupiter quotes (worse of two, 2 s apart) + measured costs (COST_FACTORS.md).

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 1182 / 199 / 21 | 1182 | 23% | +0.2805 | -0.2108 | **-0.0969** | -114.5528 | 16.767 (top-ups 111.78) | -115.385 | 0 | 0 |
| `m1_random` | 1169 / 132 / 119 | 1169 | 24% | +0.2689 | -0.2086 | **-0.0946** | -110.6216 | 19.386 (top-ups 110.33) | -112.059 | 0 | 0 |

- Exit reasons: {'take_profit': 575, 'stop_loss': 1511, 'no_volume_15m': 264, 'max_hold_60m': 1}
- Sells priced by the verified curve formula because Jupiter had no route: 1046
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +3.381, m1_random +7.269
- Circuit breakers fired: 109
- Stream gaps logged: 122491

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.

## Since amendment B2 (2026-11-24 00:00 UTC, exits from the price paid) — the comparison that counts now

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 200 / 27 / 0 | 200 | 24% | +0.3065 | -0.1907 | **-0.0714** | -14.2811 | 16.767 (top-ups 111.78) | -16.208 | 0 | 0 |
| `m1_random` | 171 / 22 / 4 | 171 | 20% | +0.3781 | -0.1821 | **-0.0674** | -11.5278 | 19.386 (top-ups 110.33) | -12.535 | 0 | 0 |

- Exit reasons: {'stop_loss': 221, 'take_profit': 87, 'no_volume_15m': 63}
- Sells priced by the verified curve formula because Jupiter had no route: 206
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +0.495, m1_random +0.642
- Circuit breakers fired: 13
- Stream gaps logged: 18527

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.
