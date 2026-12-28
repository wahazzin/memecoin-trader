# Paper bot check-in (2026-12-28 00:09 UTC)

> PAPER ONLY. Fills = live Jupiter quotes (worse of two, 2 s apart) + measured costs (COST_FACTORS.md).

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 1477 / 243 / 21 | 1475 | 22% | +0.2927 | -0.2067 | **-0.0963** | -142.0830 | 16.894 (top-ups 139.42) | -142.887 | 2 | 0 |
| `m1_random` | 1522 / 184 / 129 | 1520 | 23% | +0.2928 | -0.2078 | **-0.0902** | -137.1063 | 20.389 (top-ups 138.12) | -138.327 | 2 | 0 |

- Exit reasons: {'take_profit': 680, 'stop_loss': 1917, 'no_volume_15m': 397, 'max_hold_60m': 1}
- Sells priced by the verified curve formula because Jupiter had no route: 1472
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +3.643, m1_random +8.436
- Circuit breakers fired: 135
- Stream gaps logged: 144174

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.

## Since amendment B2 (2026-11-24 00:00 UTC, exits from the price paid) — the comparison that counts now

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 495 / 71 / 0 | 493 | 20% | +0.3326 | -0.1910 | **-0.0848** | -41.8113 | 16.894 (top-ups 139.42) | -43.710 | 2 | 0 |
| `m1_random` | 524 / 74 / 14 | 522 | 22% | +0.3781 | -0.1974 | **-0.0728** | -38.0125 | 20.389 (top-ups 138.12) | -38.803 | 2 | 0 |

- Exit reasons: {'stop_loss': 627, 'take_profit': 192, 'no_volume_15m': 196}
- Sells priced by the verified curve formula because Jupiter had no route: 632
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +0.757, m1_random +1.809
- Circuit breakers fired: 39
- Stream gaps logged: 40210

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.
