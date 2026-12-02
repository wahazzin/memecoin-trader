# Paper bot check-in (2026-12-02 00:59 UTC)

> PAPER ONLY. Fills = live Jupiter quotes (worse of two, 2 s apart) + measured costs (COST_FACTORS.md).

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 1275 / 216 / 21 | 1274 | 23% | +0.2857 | -0.2084 | **-0.0936** | -119.2478 | 12.013 (top-ups 111.78) | -120.129 | 1 | 0 |
| `m1_random` | 1254 / 140 / 119 | 1254 | 24% | +0.2830 | -0.2081 | **-0.0914** | -114.6561 | 15.534 (top-ups 110.33) | -116.312 | 0 | 0 |

- Exit reasons: {'take_profit': 606, 'stop_loss': 1618, 'no_volume_15m': 303, 'max_hold_60m': 1}
- Sells priced by the verified curve formula because Jupiter had no route: 1166
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +3.545, m1_random +7.336
- Circuit breakers fired: 113
- Stream gaps logged: 129628

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.

## Since amendment B2 (2026-11-24 00:00 UTC, exits from the price paid) — the comparison that counts now

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 293 / 44 / 0 | 292 | 24% | +0.3204 | -0.1865 | **-0.0650** | -18.9761 | 12.013 (top-ups 111.78) | -20.952 | 1 | 0 |
| `m1_random` | 256 / 30 / 4 | 256 | 21% | +0.4172 | -0.1886 | **-0.0608** | -15.5623 | 15.534 (top-ups 110.33) | -16.788 | 0 | 0 |

- Exit reasons: {'stop_loss': 328, 'take_profit': 118, 'no_volume_15m': 102}
- Sells priced by the verified curve formula because Jupiter had no route: 326
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +0.659, m1_random +0.709
- Circuit breakers fired: 17
- Stream gaps logged: 25664

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.
