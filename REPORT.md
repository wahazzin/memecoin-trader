# Paper bot check-in (2026-12-01 01:04 UTC)

> PAPER ONLY. Fills = live Jupiter quotes (worse of two, 2 s apart) + measured costs (COST_FACTORS.md).

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 1206 / 202 / 21 | 1206 | 23% | +0.2790 | -0.2092 | **-0.0971** | -117.0742 | 14.241 (top-ups 111.78) | -117.902 | 0 | 0 |
| `m1_random` | 1221 / 140 / 119 | 1221 | 24% | +0.2730 | -0.2084 | **-0.0936** | -114.3349 | 14.948 (top-ups 110.33) | -115.535 | 0 | 0 |

- Exit reasons: {'take_profit': 587, 'stop_loss': 1558, 'no_volume_15m': 281, 'max_hold_60m': 1}
- Sells priced by the verified curve formula because Jupiter had no route: 1096
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +3.386, m1_random +7.335
- Circuit breakers fired: 111
- Stream gaps logged: 126109

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.

## Since amendment B2 (2026-11-24 00:00 UTC, exits from the price paid) — the comparison that counts now

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 224 / 30 / 0 | 224 | 23% | +0.2967 | -0.1846 | **-0.0750** | -16.8025 | 14.241 (top-ups 111.78) | -18.724 | 0 | 0 |
| `m1_random` | 223 / 30 / 4 | 223 | 21% | +0.3755 | -0.1869 | **-0.0683** | -15.2411 | 14.948 (top-ups 110.33) | -16.011 | 0 | 0 |

- Exit reasons: {'stop_loss': 268, 'take_profit': 99, 'no_volume_15m': 80}
- Sells priced by the verified curve formula because Jupiter had no route: 256
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +0.500, m1_random +0.708
- Circuit breakers fired: 15
- Stream gaps logged: 22145

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.
