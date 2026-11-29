# Paper bot check-in (2026-11-29 00:01 UTC)

> PAPER ONLY. Fills = live Jupiter quotes (worse of two, 2 s apart) + measured costs (COST_FACTORS.md).

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 1115 / 189 / 21 | 1112 | 23% | +0.2802 | -0.2136 | **-0.0990** | -110.1335 | 6.979 (top-ups 97.55) | -110.948 | 3 | 0 |
| `m1_random` | 1103 / 123 / 118 | 1103 | 24% | +0.2569 | -0.2113 | **-0.0988** | -109.0026 | 7.025 (top-ups 96.30) | -109.428 | 0 | 0 |

- Exit reasons: {'take_profit': 538, 'stop_loss': 1439, 'no_volume_15m': 237, 'max_hold_60m': 1}
- Sells priced by the verified curve formula because Jupiter had no route: 974
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +3.198, m1_random +7.042
- Circuit breakers fired: 106
- Stream gaps logged: 120461

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.

## Since amendment B2 (2026-11-24 00:00 UTC, exits from the price paid) — the comparison that counts now

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 133 / 17 / 0 | 130 | 25% | +0.3167 | -0.2040 | **-0.0759** | -9.8619 | 6.979 (top-ups 97.55) | -11.770 | 3 | 0 |
| `m1_random` | 105 / 13 / 3 | 105 | 20% | +0.2988 | -0.1927 | **-0.0944** | -9.9089 | 7.025 (top-ups 96.30) | -9.904 | 0 | 0 |

- Exit reasons: {'stop_loss': 149, 'take_profit': 50, 'no_volume_15m': 36}
- Sells priced by the verified curve formula because Jupiter had no route: 134
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +0.312, m1_random +0.415
- Circuit breakers fired: 10
- Stream gaps logged: 16497

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.
