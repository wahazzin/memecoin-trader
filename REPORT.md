# Paper bot check-in (2026-12-02 00:11 UTC)

> PAPER ONLY. Fills = live Jupiter quotes (worse of two, 2 s apart) + measured costs (COST_FACTORS.md).

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 1225 / 206 / 21 | 1216 | 23% | +0.2833 | -0.2091 | **-0.0953** | -115.8683 | 15.583 (top-ups 111.78) | -118.241 | 9 | 0 |
| `m1_random` | 1236 / 140 / 119 | 1234 | 24% | +0.2798 | -0.2078 | **-0.0920** | -113.5178 | 16.553 (top-ups 110.33) | -116.312 | 2 | 0 |

- Exit reasons: {'take_profit': 592, 'stop_loss': 1574, 'no_volume_15m': 283, 'max_hold_60m': 1}
- Sells priced by the verified curve formula because Jupiter had no route: 1111
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +3.470, m1_random +7.335
- Circuit breakers fired: 112
- Stream gaps logged: 129381

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.

## Since amendment B2 (2026-11-24 00:00 UTC, exits from the price paid) — the comparison that counts now

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 243 / 34 / 0 | 234 | 24% | +0.3176 | -0.1847 | **-0.0667** | -15.5966 | 15.583 (top-ups 111.78) | -19.063 | 9 | 0 |
| `m1_random` | 238 / 30 / 4 | 236 | 21% | +0.4120 | -0.1851 | **-0.0611** | -14.4241 | 16.553 (top-ups 110.33) | -16.788 | 2 | 0 |

- Exit reasons: {'stop_loss': 284, 'take_profit': 104, 'no_volume_15m': 82}
- Sells priced by the verified curve formula because Jupiter had no route: 271
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +0.584, m1_random +0.708
- Circuit breakers fired: 16
- Stream gaps logged: 25417

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.
