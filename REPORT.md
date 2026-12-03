# Paper bot check-in (2026-12-03 00:20 UTC)

> PAPER ONLY. Fills = live Jupiter quotes (worse of two, 2 s apart) + measured costs (COST_FACTORS.md).

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 1287 / 216 / 21 | 1287 | 23% | +0.2857 | -0.2077 | **-0.0942** | -121.2344 | 10.049 (top-ups 111.78) | -122.101 | 0 | 0 |
| `m1_random` | 1286 / 144 / 121 | 1283 | 23% | +0.2837 | -0.2083 | **-0.0928** | -119.1174 | 10.619 (top-ups 110.33) | -119.864 | 3 | 0 |

- Exit reasons: {'take_profit': 609, 'stop_loss': 1646, 'no_volume_15m': 314, 'max_hold_60m': 1}
- Sells priced by the verified curve formula because Jupiter had no route: 1193
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +3.557, m1_random +7.340
- Circuit breakers fired: 115
- Stream gaps logged: 130568

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.

## Since amendment B2 (2026-11-24 00:00 UTC, exits from the price paid) — the comparison that counts now

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 305 / 44 / 0 | 305 | 23% | +0.3204 | -0.1846 | **-0.0687** | -20.9627 | 10.049 (top-ups 111.78) | -22.924 | 0 | 0 |
| `m1_random` | 288 / 34 / 6 | 285 | 20% | +0.4139 | -0.1913 | **-0.0703** | -20.0236 | 10.619 (top-ups 110.33) | -20.340 | 3 | 0 |

- Exit reasons: {'stop_loss': 356, 'take_profit': 121, 'no_volume_15m': 113}
- Sells priced by the verified curve formula because Jupiter had no route: 353
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +0.671, m1_random +0.714
- Circuit breakers fired: 19
- Stream gaps logged: 26604

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.
