# Paper bot check-in (2026-12-28 00:20 UTC)

> PAPER ONLY. Fills = live Jupiter quotes (worse of two, 2 s apart) + measured costs (COST_FACTORS.md).

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 1477 / 243 / 21 | 1477 | 22% | +0.2913 | -0.2067 | **-0.0961** | -141.9495 | 16.896 (top-ups 139.42) | -142.887 | 0 | 0 |
| `m1_random` | 1526 / 184 / 129 | 1525 | 23% | +0.2928 | -0.2072 | **-0.0902** | -137.5119 | 20.349 (top-ups 138.12) | -138.327 | 1 | 0 |

- Exit reasons: {'take_profit': 680, 'stop_loss': 1920, 'no_volume_15m': 401, 'max_hold_60m': 1}
- Sells priced by the verified curve formula because Jupiter had no route: 1478
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +3.643, m1_random +8.436
- Circuit breakers fired: 135
- Stream gaps logged: 144176

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.

## Since amendment B2 (2026-11-24 00:00 UTC, exits from the price paid) — the comparison that counts now

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 495 / 71 / 0 | 495 | 21% | +0.3274 | -0.1910 | **-0.0842** | -41.6778 | 16.896 (top-ups 139.42) | -43.710 | 0 | 0 |
| `m1_random` | 528 / 74 / 14 | 527 | 21% | +0.3781 | -0.1960 | **-0.0729** | -38.4182 | 20.349 (top-ups 138.12) | -38.803 | 1 | 0 |

- Exit reasons: {'stop_loss': 630, 'take_profit': 192, 'no_volume_15m': 200}
- Sells priced by the verified curve formula because Jupiter had no route: 638
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +0.757, m1_random +1.809
- Circuit breakers fired: 39
- Stream gaps logged: 40212

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.
