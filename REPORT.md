# Paper bot check-in (2026-12-28 00:35 UTC)

> PAPER ONLY. Fills = live Jupiter quotes (worse of two, 2 s apart) + measured costs (COST_FACTORS.md).

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 1477 / 243 / 21 | 1477 | 22% | +0.2913 | -0.2067 | **-0.0961** | -141.9495 | 16.898 (top-ups 139.42) | -142.887 | 0 | 0 |
| `m1_random` | 1532 / 185 / 129 | 1530 | 23% | +0.2922 | -0.2074 | **-0.0902** | -137.9320 | 19.720 (top-ups 138.12) | -138.561 | 2 | 0 |

- Exit reasons: {'take_profit': 681, 'stop_loss': 1924, 'no_volume_15m': 401, 'max_hold_60m': 1}
- Sells priced by the verified curve formula because Jupiter had no route: 1480
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +3.643, m1_random +8.440
- Circuit breakers fired: 135
- Stream gaps logged: 144186

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.

## Since amendment B2 (2026-11-24 00:00 UTC, exits from the price paid) — the comparison that counts now

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 495 / 71 / 0 | 495 | 21% | +0.3274 | -0.1910 | **-0.0842** | -41.6778 | 16.898 (top-ups 139.42) | -43.710 | 0 | 0 |
| `m1_random` | 534 / 75 / 14 | 532 | 22% | +0.3748 | -0.1965 | **-0.0730** | -38.8382 | 19.720 (top-ups 138.12) | -39.037 | 2 | 0 |

- Exit reasons: {'stop_loss': 634, 'take_profit': 193, 'no_volume_15m': 200}
- Sells priced by the verified curve formula because Jupiter had no route: 640
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +0.757, m1_random +1.814
- Circuit breakers fired: 39
- Stream gaps logged: 40222

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.
