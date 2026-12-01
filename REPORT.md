# Paper bot check-in (2026-12-01 00:53 UTC)

> PAPER ONLY. Fills = live Jupiter quotes (worse of two, 2 s apart) + measured costs (COST_FACTORS.md).

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 1206 / 202 / 21 | 1206 | 23% | +0.2790 | -0.2092 | **-0.0971** | -117.0742 | 14.241 (top-ups 111.78) | -117.902 | 0 | 0 |
| `m1_random` | 1218 / 140 / 119 | 1218 | 24% | +0.2715 | -0.2085 | **-0.0942** | -114.7684 | 15.951 (top-ups 110.33) | -114.532 | 0 | 0 |

- Exit reasons: {'take_profit': 586, 'stop_loss': 1556, 'no_volume_15m': 281, 'max_hold_60m': 1}
- Sells priced by the verified curve formula because Jupiter had no route: 1094
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +3.386, m1_random +7.335
- Circuit breakers fired: 111
- Stream gaps logged: 126043

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.

## Since amendment B2 (2026-11-24 00:00 UTC, exits from the price paid) — the comparison that counts now

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 224 / 30 / 0 | 224 | 23% | +0.2967 | -0.1846 | **-0.0750** | -16.8025 | 14.241 (top-ups 111.78) | -18.724 | 0 | 0 |
| `m1_random` | 220 / 30 / 4 | 220 | 21% | +0.3683 | -0.1875 | **-0.0712** | -15.6747 | 15.951 (top-ups 110.33) | -15.008 | 0 | 0 |

- Exit reasons: {'stop_loss': 266, 'take_profit': 98, 'no_volume_15m': 80}
- Sells priced by the verified curve formula because Jupiter had no route: 254
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +0.500, m1_random +0.708
- Circuit breakers fired: 15
- Stream gaps logged: 22079

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.
