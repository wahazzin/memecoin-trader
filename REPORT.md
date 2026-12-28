# Paper bot check-in (2026-12-28 00:46 UTC)

> PAPER ONLY. Fills = live Jupiter quotes (worse of two, 2 s apart) + measured costs (COST_FACTORS.md).

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 1477 / 243 / 21 | 1477 | 22% | +0.2913 | -0.2067 | **-0.0961** | -141.9495 | 16.898 (top-ups 139.42) | -142.887 | 0 | 0 |
| `m1_random` | 1538 / 185 / 129 | 1536 | 23% | +0.2922 | -0.2076 | **-0.0908** | -139.4051 | 19.073 (top-ups 138.12) | -139.208 | 2 | 0 |

- Exit reasons: {'take_profit': 681, 'stop_loss': 1930, 'no_volume_15m': 401, 'max_hold_60m': 1}
- Sells priced by the verified curve formula because Jupiter had no route: 1484
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +3.643, m1_random +8.440
- Circuit breakers fired: 135
- Stream gaps logged: 144204

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.

## Since amendment B2 (2026-11-24 00:00 UTC, exits from the price paid) — the comparison that counts now

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 495 / 71 / 0 | 495 | 21% | +0.3274 | -0.1910 | **-0.0842** | -41.6778 | 16.898 (top-ups 139.42) | -43.710 | 0 | 0 |
| `m1_random` | 540 / 75 / 14 | 538 | 21% | +0.3748 | -0.1972 | **-0.0749** | -40.3113 | 19.073 (top-ups 138.12) | -39.684 | 2 | 0 |

- Exit reasons: {'stop_loss': 640, 'take_profit': 193, 'no_volume_15m': 200}
- Sells priced by the verified curve formula because Jupiter had no route: 644
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +0.757, m1_random +1.814
- Circuit breakers fired: 39
- Stream gaps logged: 40240

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.
