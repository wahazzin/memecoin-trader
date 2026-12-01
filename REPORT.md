# Paper bot check-in (2026-12-01 00:06 UTC)

> PAPER ONLY. Fills = live Jupiter quotes (worse of two, 2 s apart) + measured costs (COST_FACTORS.md).

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 1193 / 200 / 21 | 1188 | 23% | +0.2803 | -0.2106 | **-0.0970** | -115.2331 | 16.415 (top-ups 111.78) | -115.727 | 5 | 0 |
| `m1_random` | 1209 / 139 / 119 | 1208 | 24% | +0.2734 | -0.2083 | **-0.0939** | -113.4107 | 16.630 (top-ups 110.33) | -113.853 | 1 | 0 |

- Exit reasons: {'take_profit': 583, 'stop_loss': 1542, 'no_volume_15m': 270, 'max_hold_60m': 1}
- Sells priced by the verified curve formula because Jupiter had no route: 1071
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +3.386, m1_random +7.299
- Circuit breakers fired: 110
- Stream gaps logged: 125763

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.

## Since amendment B2 (2026-11-24 00:00 UTC, exits from the price paid) — the comparison that counts now

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 211 / 28 / 0 | 206 | 24% | +0.3045 | -0.1903 | **-0.0726** | -14.9614 | 16.415 (top-ups 111.78) | -16.549 | 5 | 0 |
| `m1_random` | 211 / 29 / 4 | 210 | 20% | +0.3874 | -0.1855 | **-0.0682** | -14.3170 | 16.630 (top-ups 110.33) | -14.329 | 1 | 0 |

- Exit reasons: {'stop_loss': 252, 'take_profit': 95, 'no_volume_15m': 69}
- Sells priced by the verified curve formula because Jupiter had no route: 231
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +0.500, m1_random +0.672
- Circuit breakers fired: 14
- Stream gaps logged: 21799

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.
