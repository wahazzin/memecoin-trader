# Paper bot check-in (2026-12-02 01:04 UTC)

> PAPER ONLY. Fills = live Jupiter quotes (worse of two, 2 s apart) + measured costs (COST_FACTORS.md).

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 1275 / 216 / 21 | 1275 | 23% | +0.2857 | -0.2082 | **-0.0935** | -119.2719 | 12.013 (top-ups 111.78) | -120.129 | 0 | 0 |
| `m1_random` | 1255 / 140 / 119 | 1255 | 24% | +0.2830 | -0.2083 | **-0.0916** | -115.0117 | 14.975 (top-ups 110.33) | -116.312 | 0 | 0 |

- Exit reasons: {'take_profit': 606, 'stop_loss': 1619, 'no_volume_15m': 304, 'max_hold_60m': 1}
- Sells priced by the verified curve formula because Jupiter had no route: 1167
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +3.545, m1_random +7.336
- Circuit breakers fired: 113
- Stream gaps logged: 129645

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.

## Since amendment B2 (2026-11-24 00:00 UTC, exits from the price paid) — the comparison that counts now

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 293 / 44 / 0 | 293 | 24% | +0.3204 | -0.1858 | **-0.0648** | -19.0002 | 12.013 (top-ups 111.78) | -20.952 | 0 | 0 |
| `m1_random` | 257 / 30 / 4 | 257 | 21% | +0.4172 | -0.1894 | **-0.0619** | -15.9179 | 14.975 (top-ups 110.33) | -16.788 | 0 | 0 |

- Exit reasons: {'stop_loss': 329, 'take_profit': 118, 'no_volume_15m': 103}
- Sells priced by the verified curve formula because Jupiter had no route: 327
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +0.659, m1_random +0.709
- Circuit breakers fired: 17
- Stream gaps logged: 25681

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.
