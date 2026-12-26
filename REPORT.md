# Paper bot check-in (2026-12-26 00:12 UTC)

> PAPER ONLY. Fills = live Jupiter quotes (worse of two, 2 s apart) + measured costs (COST_FACTORS.md).

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 1449 / 238 / 21 | 1447 | 22% | +0.2953 | -0.2068 | **-0.0951** | -137.5590 | 7.825 (top-ups 125.99) | -138.574 | 2 | 0 |
| `m1_random` | 1500 / 181 / 129 | 1496 | 24% | +0.2926 | -0.2085 | **-0.0902** | -134.9890 | 8.539 (top-ups 124.80) | -136.415 | 4 | 0 |

- Exit reasons: {'take_profit': 674, 'stop_loss': 1883, 'no_volume_15m': 385, 'max_hold_60m': 1}
- Sells priced by the verified curve formula because Jupiter had no route: 1443
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +3.643, m1_random +8.416
- Circuit breakers fired: 131
- Stream gaps logged: 136939

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.

## Since amendment B2 (2026-11-24 00:00 UTC, exits from the price paid) — the comparison that counts now

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 467 / 66 / 0 | 465 | 21% | +0.3430 | -0.1903 | **-0.0802** | -37.2873 | 7.825 (top-ups 125.99) | -39.396 | 2 | 0 |
| `m1_random` | 502 / 71 / 14 | 498 | 22% | +0.3807 | -0.1989 | **-0.0721** | -35.8952 | 8.539 (top-ups 124.80) | -36.890 | 4 | 0 |

- Exit reasons: {'stop_loss': 593, 'take_profit': 186, 'no_volume_15m': 184}
- Sells priced by the verified curve formula because Jupiter had no route: 603
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +0.757, m1_random +1.790
- Circuit breakers fired: 35
- Stream gaps logged: 32975

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.
