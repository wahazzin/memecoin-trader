# Paper bot check-in (2026-11-29 00:17 UTC)

> PAPER ONLY. Fills = live Jupiter quotes (worse of two, 2 s apart) + measured costs (COST_FACTORS.md).

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 1138 / 192 / 21 | 1128 | 23% | +0.2834 | -0.2137 | **-0.0969** | -109.3330 | 7.263 (top-ups 97.55) | -111.181 | 10 | 0 |
| `m1_random` | 1108 / 124 / 118 | 1105 | 24% | +0.2568 | -0.2112 | **-0.0985** | -108.8921 | 6.862 (top-ups 96.30) | -109.590 | 3 | 0 |

- Exit reasons: {'take_profit': 548, 'stop_loss': 1447, 'no_volume_15m': 237, 'max_hold_60m': 1}
- Sells priced by the verified curve formula because Jupiter had no route: 984
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +3.333, m1_random +7.046
- Circuit breakers fired: 106
- Stream gaps logged: 120466

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.

## Since amendment B2 (2026-11-24 00:00 UTC, exits from the price paid) — the comparison that counts now

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 156 / 20 / 0 | 146 | 27% | +0.3318 | -0.2056 | **-0.0621** | -9.0613 | 7.263 (top-ups 97.55) | -12.003 | 10 | 0 |
| `m1_random` | 110 / 14 / 3 | 107 | 21% | +0.2958 | -0.1918 | **-0.0916** | -9.7984 | 6.862 (top-ups 96.30) | -10.066 | 3 | 0 |

- Exit reasons: {'stop_loss': 157, 'take_profit': 60, 'no_volume_15m': 36}
- Sells priced by the verified curve formula because Jupiter had no route: 144
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +0.447, m1_random +0.419
- Circuit breakers fired: 10
- Stream gaps logged: 16502

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.
