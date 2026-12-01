# Paper bot check-in (2026-12-01 16:20 UTC)

> PAPER ONLY. Fills = live Jupiter quotes (worse of two, 2 s apart) + measured costs (COST_FACTORS.md).

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 1206 / 202 / 21 | 1206 | 23% | +0.2790 | -0.2092 | **-0.0971** | -117.0742 | 14.241 (top-ups 111.78) | -117.902 | 0 | 0 |
| `m1_random` | 1233 / 140 / 119 | 1233 | 24% | +0.2729 | -0.2078 | **-0.0939** | -115.8152 | 14.173 (top-ups 110.33) | -116.312 | 0 | 0 |

- Exit reasons: {'take_profit': 589, 'stop_loss': 1566, 'no_volume_15m': 283, 'max_hold_60m': 1}
- Sells priced by the verified curve formula because Jupiter had no route: 1104
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +3.386, m1_random +7.335
- Circuit breakers fired: 112
- Stream gaps logged: 127685

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.

## Since amendment B2 (2026-11-24 00:00 UTC, exits from the price paid) — the comparison that counts now

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 224 / 30 / 0 | 224 | 23% | +0.2967 | -0.1846 | **-0.0750** | -16.8025 | 14.241 (top-ups 111.78) | -18.724 | 0 | 0 |
| `m1_random` | 235 / 30 / 4 | 235 | 20% | +0.3727 | -0.1851 | **-0.0712** | -16.7214 | 14.173 (top-ups 110.33) | -16.788 | 0 | 0 |

- Exit reasons: {'stop_loss': 276, 'take_profit': 101, 'no_volume_15m': 82}
- Sells priced by the verified curve formula because Jupiter had no route: 264
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +0.500, m1_random +0.708
- Circuit breakers fired: 16
- Stream gaps logged: 23721

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.
