# Paper bot check-in (2026-11-29 00:38 UTC)

> PAPER ONLY. Fills = live Jupiter quotes (worse of two, 2 s apart) + measured costs (COST_FACTORS.md).

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 1152 / 193 / 21 | 1151 | 23% | +0.2826 | -0.2115 | **-0.0964** | -110.9742 | 6.111 (top-ups 97.55) | -111.801 | 1 | 0 |
| `m1_random` | 1115 / 124 / 118 | 1115 | 24% | +0.2578 | -0.2105 | **-0.0980** | -109.2360 | 6.757 (top-ups 96.30) | -110.454 | 0 | 0 |

- Exit reasons: {'take_profit': 553, 'stop_loss': 1462, 'no_volume_15m': 250, 'max_hold_60m': 1}
- Sells priced by the verified curve formula because Jupiter had no route: 1002
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +3.344, m1_random +7.109
- Circuit breakers fired: 107
- Stream gaps logged: 120483

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.

## Since amendment B2 (2026-11-24 00:00 UTC, exits from the price paid) — the comparison that counts now

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 170 / 21 / 0 | 169 | 25% | +0.3235 | -0.1913 | **-0.0633** | -10.7025 | 6.111 (top-ups 97.55) | -12.623 | 1 | 0 |
| `m1_random` | 117 / 14 / 3 | 117 | 21% | +0.3037 | -0.1874 | **-0.0867** | -10.1422 | 6.757 (top-ups 96.30) | -10.930 | 0 | 0 |

- Exit reasons: {'stop_loss': 172, 'take_profit': 65, 'no_volume_15m': 49}
- Sells priced by the verified curve formula because Jupiter had no route: 162
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +0.458, m1_random +0.482
- Circuit breakers fired: 11
- Stream gaps logged: 16519

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.
