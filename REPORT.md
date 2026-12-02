# Paper bot check-in (2026-12-02 00:38 UTC)

> PAPER ONLY. Fills = live Jupiter quotes (worse of two, 2 s apart) + measured costs (COST_FACTORS.md).

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 1254 / 210 / 21 | 1248 | 23% | +0.2860 | -0.2084 | **-0.0935** | -116.6564 | 14.353 (top-ups 111.78) | -118.241 | 6 | 0 |
| `m1_random` | 1244 / 140 / 119 | 1244 | 24% | +0.2827 | -0.2077 | **-0.0910** | -113.2580 | 16.728 (top-ups 110.33) | -116.312 | 0 | 0 |

- Exit reasons: {'take_profit': 599, 'stop_loss': 1596, 'no_volume_15m': 296, 'max_hold_60m': 1}
- Sells priced by the verified curve formula because Jupiter had no route: 1142
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +3.484, m1_random +7.335
- Circuit breakers fired: 112
- Stream gaps logged: 129538

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.

## Since amendment B2 (2026-11-24 00:00 UTC, exits from the price paid) — the comparison that counts now

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 272 / 38 / 0 | 266 | 24% | +0.3249 | -0.1841 | **-0.0616** | -16.3847 | 14.353 (top-ups 111.78) | -19.063 | 6 | 0 |
| `m1_random` | 246 / 30 / 4 | 246 | 21% | +0.4206 | -0.1858 | **-0.0576** | -14.1643 | 16.728 (top-ups 110.33) | -16.788 | 0 | 0 |

- Exit reasons: {'stop_loss': 306, 'take_profit': 111, 'no_volume_15m': 95}
- Sells priced by the verified curve formula because Jupiter had no route: 302
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +0.598, m1_random +0.708
- Circuit breakers fired: 16
- Stream gaps logged: 25574

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.
