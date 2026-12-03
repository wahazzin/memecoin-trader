# Paper bot check-in (2026-12-03 00:09 UTC)

> PAPER ONLY. Fills = live Jupiter quotes (worse of two, 2 s apart) + measured costs (COST_FACTORS.md).

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 1287 / 216 / 21 | 1283 | 23% | +0.2857 | -0.2084 | **-0.0944** | -121.1340 | 10.041 (top-ups 111.78) | -122.101 | 4 | 0 |
| `m1_random` | 1279 / 142 / 120 | 1279 | 24% | +0.2837 | -0.2082 | **-0.0925** | -118.2721 | 11.707 (top-ups 110.33) | -118.776 | 0 | 0 |

- Exit reasons: {'take_profit': 609, 'stop_loss': 1642, 'no_volume_15m': 310, 'max_hold_60m': 1}
- Sells priced by the verified curve formula because Jupiter had no route: 1185
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +3.557, m1_random +7.340
- Circuit breakers fired: 115
- Stream gaps logged: 130568

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.

## Since amendment B2 (2026-11-24 00:00 UTC, exits from the price paid) — the comparison that counts now

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 305 / 44 / 0 | 301 | 23% | +0.3204 | -0.1874 | **-0.0693** | -20.8623 | 10.041 (top-ups 111.78) | -22.924 | 4 | 0 |
| `m1_random` | 281 / 32 / 5 | 281 | 20% | +0.4139 | -0.1909 | **-0.0683** | -19.1783 | 11.707 (top-ups 110.33) | -19.252 | 0 | 0 |

- Exit reasons: {'stop_loss': 352, 'take_profit': 121, 'no_volume_15m': 109}
- Sells priced by the verified curve formula because Jupiter had no route: 345
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +0.671, m1_random +0.714
- Circuit breakers fired: 19
- Stream gaps logged: 26604

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.
