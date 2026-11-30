# Paper bot check-in (2026-11-30 00:19 UTC)

> PAPER ONLY. Fills = live Jupiter quotes (worse of two, 2 s apart) + measured costs (COST_FACTORS.md).

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 1182 / 199 / 21 | 1177 | 23% | +0.2805 | -0.2118 | **-0.0972** | -114.3698 | 16.757 (top-ups 111.78) | -115.385 | 5 | 0 |
| `m1_random` | 1130 / 128 / 119 | 1127 | 24% | +0.2568 | -0.2097 | **-0.0980** | -110.4166 | 19.678 (top-ups 110.33) | -110.908 | 3 | 0 |

- Exit reasons: {'take_profit': 567, 'stop_loss': 1486, 'no_volume_15m': 250, 'max_hold_60m': 1}
- Sells priced by the verified curve formula because Jupiter had no route: 1022
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +3.381, m1_random +7.151
- Circuit breakers fired: 109
- Stream gaps logged: 122212

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.

## Since amendment B2 (2026-11-24 00:00 UTC, exits from the price paid) — the comparison that counts now

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 200 / 27 / 0 | 195 | 25% | +0.3065 | -0.1960 | **-0.0723** | -14.0981 | 16.757 (top-ups 111.78) | -16.208 | 5 | 0 |
| `m1_random` | 132 / 18 / 4 | 129 | 20% | +0.2899 | -0.1831 | **-0.0878** | -11.3229 | 19.678 (top-ups 110.33) | -11.384 | 3 | 0 |

- Exit reasons: {'stop_loss': 196, 'take_profit': 79, 'no_volume_15m': 49}
- Sells priced by the verified curve formula because Jupiter had no route: 182
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +0.495, m1_random +0.525
- Circuit breakers fired: 13
- Stream gaps logged: 18248

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.
