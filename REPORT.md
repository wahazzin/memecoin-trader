# Paper bot check-in (2026-12-04 00:01 UTC)

> PAPER ONLY. Fills = live Jupiter quotes (worse of two, 2 s apart) + measured costs (COST_FACTORS.md).

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 1288 / 216 / 21 | 1287 | 23% | +0.2857 | -0.2077 | **-0.0942** | -121.2344 | 10.049 (top-ups 111.78) | -122.101 | 1 | 0 |
| `m1_random` | 1290 / 144 / 122 | 1290 | 23% | +0.2834 | -0.2078 | **-0.0928** | -119.7121 | 10.050 (top-ups 110.33) | -120.441 | 0 | 0 |

- Exit reasons: {'take_profit': 610, 'stop_loss': 1647, 'no_volume_15m': 319, 'max_hold_60m': 1}
- Sells priced by the verified curve formula because Jupiter had no route: 1199
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +3.557, m1_random +7.381
- Circuit breakers fired: 116
- Stream gaps logged: 131418

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.

## Since amendment B2 (2026-11-24 00:00 UTC, exits from the price paid) — the comparison that counts now

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 306 / 44 / 0 | 305 | 23% | +0.3204 | -0.1846 | **-0.0687** | -20.9627 | 10.049 (top-ups 111.78) | -22.924 | 1 | 0 |
| `m1_random` | 292 / 34 / 7 | 292 | 20% | +0.4104 | -0.1898 | **-0.0706** | -20.6183 | 10.050 (top-ups 110.33) | -20.917 | 0 | 0 |

- Exit reasons: {'stop_loss': 357, 'take_profit': 122, 'no_volume_15m': 118}
- Sells priced by the verified curve formula because Jupiter had no route: 359
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +0.671, m1_random +0.754
- Circuit breakers fired: 20
- Stream gaps logged: 27454

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.
