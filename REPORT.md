# Paper bot check-in (2026-12-02 00:06 UTC)

> PAPER ONLY. Fills = live Jupiter quotes (worse of two, 2 s apart) + measured costs (COST_FACTORS.md).

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 1215 / 205 / 21 | 1211 | 23% | +0.2845 | -0.2092 | **-0.0955** | -115.5974 | 13.902 (top-ups 111.78) | -118.241 | 4 | 0 |
| `m1_random` | 1234 / 140 / 119 | 1234 | 24% | +0.2798 | -0.2078 | **-0.0920** | -113.5178 | 14.173 (top-ups 110.33) | -116.312 | 0 | 0 |

- Exit reasons: {'take_profit': 591, 'stop_loss': 1570, 'no_volume_15m': 283, 'max_hold_60m': 1}
- Sells priced by the verified curve formula because Jupiter had no route: 1107
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +3.470, m1_random +7.335
- Circuit breakers fired: 112
- Stream gaps logged: 129345

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.

## Since amendment B2 (2026-11-24 00:00 UTC, exits from the price paid) — the comparison that counts now

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 233 / 33 / 0 | 229 | 23% | +0.3248 | -0.1849 | **-0.0669** | -15.3257 | 13.902 (top-ups 111.78) | -19.063 | 4 | 0 |
| `m1_random` | 236 / 30 / 4 | 236 | 21% | +0.4120 | -0.1851 | **-0.0611** | -14.4241 | 14.173 (top-ups 110.33) | -16.788 | 1 | 0 |

- Exit reasons: {'stop_loss': 280, 'take_profit': 103, 'no_volume_15m': 82}
- Sells priced by the verified curve formula because Jupiter had no route: 267
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +0.584, m1_random +0.708
- Circuit breakers fired: 16
- Stream gaps logged: 25381

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.
