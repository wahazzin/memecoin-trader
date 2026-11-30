# Paper bot check-in (2026-11-30 00:25 UTC)

> PAPER ONLY. Fills = live Jupiter quotes (worse of two, 2 s apart) + measured costs (COST_FACTORS.md).

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 1182 / 199 / 21 | 1180 | 23% | +0.2805 | -0.2111 | **-0.0970** | -114.4346 | 16.759 (top-ups 111.78) | -115.385 | 2 | 0 |
| `m1_random` | 1132 / 129 / 119 | 1129 | 24% | +0.2568 | -0.2098 | **-0.0982** | -110.8789 | 19.241 (top-ups 110.33) | -111.242 | 3 | 1 |

- Exit reasons: {'take_profit': 567, 'stop_loss': 1487, 'no_volume_15m': 254, 'max_hold_60m': 1}
- Sells priced by the verified curve formula because Jupiter had no route: 1026
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +3.381, m1_random +7.151
- Circuit breakers fired: 109
- Stream gaps logged: 122217

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.

## Since amendment B2 (2026-11-24 00:00 UTC, exits from the price paid) — the comparison that counts now

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 200 / 27 / 0 | 198 | 24% | +0.3065 | -0.1925 | **-0.0715** | -14.1629 | 16.759 (top-ups 111.78) | -16.208 | 2 | 0 |
| `m1_random` | 134 / 19 / 4 | 131 | 20% | +0.2899 | -0.1840 | **-0.0900** | -11.7851 | 19.241 (top-ups 110.33) | -11.718 | 3 | 1 |

- Exit reasons: {'stop_loss': 197, 'take_profit': 79, 'no_volume_15m': 53}
- Sells priced by the verified curve formula because Jupiter had no route: 186
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +0.495, m1_random +0.525
- Circuit breakers fired: 13
- Stream gaps logged: 18253

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.
