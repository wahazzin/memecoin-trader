# Paper bot check-in (2026-12-28 00:04 UTC)

> PAPER ONLY. Fills = live Jupiter quotes (worse of two, 2 s apart) + measured costs (COST_FACTORS.md).

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 1477 / 243 / 21 | 1475 | 22% | +0.2927 | -0.2067 | **-0.0963** | -142.0830 | 17.357 (top-ups 139.42) | -142.424 | 2 | 0 |
| `m1_random` | 1519 / 183 / 129 | 1516 | 23% | +0.2917 | -0.2078 | **-0.0908** | -137.6791 | 19.954 (top-ups 138.12) | -138.327 | 3 | 0 |

- Exit reasons: {'take_profit': 678, 'stop_loss': 1915, 'no_volume_15m': 397, 'max_hold_60m': 1}
- Sells priced by the verified curve formula because Jupiter had no route: 1470
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +3.643, m1_random +8.436
- Circuit breakers fired: 135
- Stream gaps logged: 144174

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.

## Since amendment B2 (2026-11-24 00:00 UTC, exits from the price paid) — the comparison that counts now

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 495 / 71 / 0 | 493 | 20% | +0.3326 | -0.1910 | **-0.0848** | -41.8113 | 17.357 (top-ups 139.42) | -43.247 | 2 | 0 |
| `m1_random` | 521 / 73 / 14 | 518 | 21% | +0.3763 | -0.1974 | **-0.0745** | -38.5853 | 19.954 (top-ups 138.12) | -38.803 | 3 | 0 |

- Exit reasons: {'stop_loss': 625, 'take_profit': 190, 'no_volume_15m': 196}
- Sells priced by the verified curve formula because Jupiter had no route: 630
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +0.757, m1_random +1.809
- Circuit breakers fired: 39
- Stream gaps logged: 40210

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.
