# Paper bot check-in (2026-12-03 00:31 UTC)

> PAPER ONLY. Fills = live Jupiter quotes (worse of two, 2 s apart) + measured costs (COST_FACTORS.md).

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 1287 / 216 / 21 | 1287 | 23% | +0.2857 | -0.2077 | **-0.0942** | -121.2344 | 10.049 (top-ups 111.78) | -122.101 | 0 | 0 |
| `m1_random` | 1289 / 144 / 122 | 1285 | 23% | +0.2837 | -0.2083 | **-0.0931** | -119.5908 | 10.042 (top-ups 110.33) | -120.441 | 4 | 0 |

- Exit reasons: {'take_profit': 609, 'stop_loss': 1647, 'no_volume_15m': 315, 'max_hold_60m': 1}
- Sells priced by the verified curve formula because Jupiter had no route: 1195
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +3.557, m1_random +7.340
- Circuit breakers fired: 116
- Stream gaps logged: 130568

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.

## Since amendment B2 (2026-11-24 00:00 UTC, exits from the price paid) — the comparison that counts now

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 305 / 44 / 0 | 305 | 23% | +0.3204 | -0.1846 | **-0.0687** | -20.9627 | 10.049 (top-ups 111.78) | -22.924 | 0 | 0 |
| `m1_random` | 291 / 34 / 7 | 287 | 20% | +0.4139 | -0.1917 | **-0.0714** | -20.4970 | 10.042 (top-ups 110.33) | -20.917 | 4 | 0 |

- Exit reasons: {'stop_loss': 357, 'take_profit': 121, 'no_volume_15m': 114}
- Sells priced by the verified curve formula because Jupiter had no route: 355
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +0.671, m1_random +0.714
- Circuit breakers fired: 20
- Stream gaps logged: 26604

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.
