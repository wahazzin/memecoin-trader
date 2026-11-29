# Paper bot check-in (2026-11-29 19:24 UTC)

> PAPER ONLY. Fills = live Jupiter quotes (worse of two, 2 s apart) + measured costs (COST_FACTORS.md).

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 1152 / 193 / 21 | 1152 | 23% | +0.2826 | -0.2116 | **-0.0966** | -111.3334 | 5.770 (top-ups 97.55) | -112.142 | 0 | 0 |
| `m1_random` | 1125 / 128 / 118 | 1125 | 24% | +0.2568 | -0.2098 | **-0.0978** | -110.0179 | 5.970 (top-ups 96.30) | -110.483 | 0 | 0 |

- Exit reasons: {'take_profit': 558, 'stop_loss': 1468, 'no_volume_15m': 250, 'max_hold_60m': 1}
- Sells priced by the verified curve formula because Jupiter had no route: 1005
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +3.344, m1_random +7.151
- Circuit breakers fired: 108
- Stream gaps logged: 121798

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.

## Since amendment B2 (2026-11-24 00:00 UTC, exits from the price paid) — the comparison that counts now

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 170 / 21 / 0 | 170 | 25% | +0.3235 | -0.1926 | **-0.0651** | -11.0617 | 5.770 (top-ups 97.55) | -12.965 | 0 | 0 |
| `m1_random` | 127 / 18 / 3 | 127 | 20% | +0.2899 | -0.1828 | **-0.0860** | -10.9241 | 5.970 (top-ups 96.30) | -10.959 | 0 | 0 |

- Exit reasons: {'stop_loss': 178, 'take_profit': 70, 'no_volume_15m': 49}
- Sells priced by the verified curve formula because Jupiter had no route: 165
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +0.458, m1_random +0.525
- Circuit breakers fired: 12
- Stream gaps logged: 17834

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.
