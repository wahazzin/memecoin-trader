# Paper bot check-in (2026-12-04 01:21 UTC)

> PAPER ONLY. Fills = live Jupiter quotes (worse of two, 2 s apart) + measured costs (COST_FACTORS.md).

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 1311 / 219 / 21 | 1311 | 23% | +0.2885 | -0.2067 | **-0.0937** | -122.8765 | 8.400 (top-ups 111.78) | -123.753 | 0 | 0 |
| `m1_random` | 1326 / 151 / 125 | 1324 | 24% | +0.2883 | -0.2085 | **-0.0903** | -119.5300 | 10.501 (top-ups 110.33) | -121.526 | 2 | 0 |

- Exit reasons: {'take_profit': 624, 'stop_loss': 1684, 'no_volume_15m': 326, 'max_hold_60m': 1}
- Sells priced by the verified curve formula because Jupiter had no route: 1234
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +3.568, m1_random +7.706
- Circuit breakers fired: 117
- Stream gaps logged: 131471

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.

## Since amendment B2 (2026-11-24 00:00 UTC, exits from the price paid) — the comparison that counts now

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 329 / 47 / 0 | 329 | 22% | +0.3302 | -0.1825 | **-0.0687** | -22.6048 | 8.400 (top-ups 111.78) | -24.575 | 0 | 0 |
| `m1_random` | 328 / 41 / 10 | 326 | 22% | +0.4087 | -0.1939 | **-0.0627** | -20.4363 | 10.501 (top-ups 110.33) | -22.002 | 2 | 0 |

- Exit reasons: {'stop_loss': 394, 'take_profit': 136, 'no_volume_15m': 125}
- Sells priced by the verified curve formula because Jupiter had no route: 394
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +0.682, m1_random +1.080
- Circuit breakers fired: 21
- Stream gaps logged: 27507

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.
