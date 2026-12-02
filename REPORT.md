# Paper bot check-in (2026-12-02 00:54 UTC)

> PAPER ONLY. Fills = live Jupiter quotes (worse of two, 2 s apart) + measured costs (COST_FACTORS.md).

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 1274 / 216 / 21 | 1272 | 23% | +0.2857 | -0.2080 | **-0.0931** | -118.4515 | 12.681 (top-ups 111.78) | -119.669 | 2 | 0 |
| `m1_random` | 1251 / 140 / 119 | 1250 | 24% | +0.2834 | -0.2081 | **-0.0913** | -114.0997 | 15.857 (top-ups 110.33) | -116.312 | 1 | 0 |

- Exit reasons: {'take_profit': 606, 'stop_loss': 1612, 'no_volume_15m': 303, 'max_hold_60m': 1}
- Sells priced by the verified curve formula because Jupiter had no route: 1163
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +3.545, m1_random +7.336
- Circuit breakers fired: 112
- Stream gaps logged: 129612

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.

## Since amendment B2 (2026-11-24 00:00 UTC, exits from the price paid) — the comparison that counts now

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 292 / 44 / 0 | 290 | 24% | +0.3204 | -0.1846 | **-0.0627** | -18.1799 | 12.681 (top-ups 111.78) | -20.492 | 2 | 0 |
| `m1_random` | 253 / 30 / 4 | 252 | 21% | +0.4223 | -0.1879 | **-0.0595** | -15.0059 | 15.857 (top-ups 110.33) | -16.788 | 1 | 0 |

- Exit reasons: {'stop_loss': 322, 'take_profit': 118, 'no_volume_15m': 102}
- Sells priced by the verified curve formula because Jupiter had no route: 323
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +0.659, m1_random +0.709
- Circuit breakers fired: 16
- Stream gaps logged: 25648

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.
