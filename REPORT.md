# Paper bot check-in (2026-12-02 01:52 UTC)

> PAPER ONLY. Fills = live Jupiter quotes (worse of two, 2 s apart) + measured costs (COST_FACTORS.md).

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 1275 / 216 / 21 | 1275 | 23% | +0.2857 | -0.2082 | **-0.0935** | -119.2719 | 12.015 (top-ups 111.78) | -120.129 | 0 | 0 |
| `m1_random` | 1266 / 141 / 119 | 1265 | 24% | +0.2842 | -0.2085 | **-0.0916** | -115.9279 | 14.022 (top-ups 110.33) | -116.461 | 1 | 0 |

- Exit reasons: {'take_profit': 609, 'stop_loss': 1624, 'no_volume_15m': 306, 'max_hold_60m': 1}
- Sells priced by the verified curve formula because Jupiter had no route: 1175
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +3.545, m1_random +7.336
- Circuit breakers fired: 113
- Stream gaps logged: 129799

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.

## Since amendment B2 (2026-11-24 00:00 UTC, exits from the price paid) — the comparison that counts now

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 293 / 44 / 0 | 293 | 24% | +0.3204 | -0.1858 | **-0.0648** | -19.0002 | 12.015 (top-ups 111.78) | -20.952 | 0 | 0 |
| `m1_random` | 268 / 31 / 4 | 267 | 21% | +0.4188 | -0.1909 | **-0.0630** | -16.8341 | 14.022 (top-ups 110.33) | -16.937 | 1 | 0 |

- Exit reasons: {'stop_loss': 334, 'take_profit': 121, 'no_volume_15m': 105}
- Sells priced by the verified curve formula because Jupiter had no route: 335
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +0.659, m1_random +0.709
- Circuit breakers fired: 17
- Stream gaps logged: 25835

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.
