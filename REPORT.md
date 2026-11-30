# Paper bot check-in (2026-11-30 00:04 UTC)

> PAPER ONLY. Fills = live Jupiter quotes (worse of two, 2 s apart) + measured costs (COST_FACTORS.md).

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 1159 / 195 / 21 | 1159 | 23% | +0.2824 | -0.2119 | **-0.0968** | -112.1481 | 20.069 (top-ups 111.78) | -112.142 | 0 | 0 |
| `m1_random` | 1127 / 128 / 118 | 1127 | 24% | +0.2568 | -0.2097 | **-0.0980** | -110.4166 | 19.601 (top-ups 110.33) | -110.882 | 0 | 0 |

- Exit reasons: {'take_profit': 561, 'stop_loss': 1474, 'no_volume_15m': 250, 'max_hold_60m': 1}
- Sells priced by the verified curve formula because Jupiter had no route: 1010
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +3.344, m1_random +7.151
- Circuit breakers fired: 108
- Stream gaps logged: 122201

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.

## Since amendment B2 (2026-11-24 00:00 UTC, exits from the price paid) — the comparison that counts now

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 177 / 23 / 0 | 177 | 25% | +0.3202 | -0.1952 | **-0.0671** | -11.8764 | 20.069 (top-ups 111.78) | -12.965 | 0 | 0 |
| `m1_random` | 129 / 18 / 3 | 129 | 20% | +0.2899 | -0.1831 | **-0.0878** | -11.3229 | 19.601 (top-ups 110.33) | -11.357 | 0 | 0 |

- Exit reasons: {'stop_loss': 184, 'take_profit': 73, 'no_volume_15m': 49}
- Sells priced by the verified curve formula because Jupiter had no route: 170
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +0.458, m1_random +0.525
- Circuit breakers fired: 12
- Stream gaps logged: 18237

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.
