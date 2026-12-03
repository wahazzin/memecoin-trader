# Paper bot check-in (2026-12-03 00:04 UTC)

> PAPER ONLY. Fills = live Jupiter quotes (worse of two, 2 s apart) + measured costs (COST_FACTORS.md).

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 1287 / 216 / 21 | 1281 | 23% | +0.2857 | -0.2084 | **-0.0942** | -120.6685 | 12.015 (top-ups 111.78) | -120.129 | 6 | 0 |
| `m1_random` | 1279 / 141 / 119 | 1279 | 24% | +0.2837 | -0.2082 | **-0.0925** | -118.2721 | 12.134 (top-ups 110.33) | -118.528 | 0 | 0 |

- Exit reasons: {'take_profit': 609, 'stop_loss': 1640, 'no_volume_15m': 310, 'max_hold_60m': 1}
- Sells priced by the verified curve formula because Jupiter had no route: 1184
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +3.552, m1_random +7.340
- Circuit breakers fired: 114
- Stream gaps logged: 130556

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.

## Since amendment B2 (2026-11-24 00:00 UTC, exits from the price paid) — the comparison that counts now

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 305 / 44 / 0 | 299 | 23% | +0.3204 | -0.1870 | **-0.0682** | -20.3968 | 12.015 (top-ups 111.78) | -20.952 | 6 | 0 |
| `m1_random` | 281 / 31 / 4 | 281 | 20% | +0.4139 | -0.1909 | **-0.0683** | -19.1783 | 12.134 (top-ups 110.33) | -19.004 | 0 | 0 |

- Exit reasons: {'stop_loss': 350, 'take_profit': 121, 'no_volume_15m': 109}
- Sells priced by the verified curve formula because Jupiter had no route: 344
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +0.666, m1_random +0.714
- Circuit breakers fired: 18
- Stream gaps logged: 26592

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.
