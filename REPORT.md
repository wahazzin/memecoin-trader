# Paper bot check-in (2026-11-29 00:54 UTC)

> PAPER ONLY. Fills = live Jupiter quotes (worse of two, 2 s apart) + measured costs (COST_FACTORS.md).

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 1152 / 193 / 21 | 1152 | 23% | +0.2826 | -0.2116 | **-0.0966** | -111.3334 | 5.770 (top-ups 97.55) | -112.142 | 0 | 0 |
| `m1_random` | 1118 / 125 / 118 | 1118 | 24% | +0.2578 | -0.2103 | **-0.0981** | -109.6677 | 6.324 (top-ups 96.30) | -110.454 | 0 | 0 |

- Exit reasons: {'take_profit': 556, 'stop_loss': 1463, 'no_volume_15m': 250, 'max_hold_60m': 1}
- Sells priced by the verified curve formula because Jupiter had no route: 1003
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +3.344, m1_random +7.109
- Circuit breakers fired: 107
- Stream gaps logged: 120492

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.

## Since amendment B2 (2026-11-24 00:00 UTC, exits from the price paid) — the comparison that counts now

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 170 / 21 / 0 | 170 | 25% | +0.3235 | -0.1926 | **-0.0651** | -11.0617 | 5.770 (top-ups 97.55) | -12.965 | 0 | 0 |
| `m1_random` | 120 / 15 / 3 | 120 | 20% | +0.3037 | -0.1861 | **-0.0881** | -10.5739 | 6.324 (top-ups 96.30) | -10.930 | 0 | 0 |

- Exit reasons: {'stop_loss': 173, 'take_profit': 68, 'no_volume_15m': 49}
- Sells priced by the verified curve formula because Jupiter had no route: 163
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +0.458, m1_random +0.482
- Circuit breakers fired: 11
- Stream gaps logged: 16528

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.
