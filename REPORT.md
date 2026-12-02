# Paper bot check-in (2026-12-02 00:33 UTC)

> PAPER ONLY. Fills = live Jupiter quotes (worse of two, 2 s apart) + measured costs (COST_FACTORS.md).

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 1243 / 209 / 21 | 1239 | 23% | +0.2855 | -0.2083 | **-0.0931** | -115.3686 | 16.013 (top-ups 111.78) | -118.241 | 4 | 0 |
| `m1_random` | 1242 / 140 / 119 | 1242 | 24% | +0.2827 | -0.2075 | **-0.0907** | -112.6474 | 17.347 (top-ups 110.33) | -116.312 | 0 | 0 |

- Exit reasons: {'take_profit': 597, 'stop_loss': 1587, 'no_volume_15m': 296, 'max_hold_60m': 1}
- Sells priced by the verified curve formula because Jupiter had no route: 1133
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +3.484, m1_random +7.335
- Circuit breakers fired: 112
- Stream gaps logged: 129516

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.

## Since amendment B2 (2026-11-24 00:00 UTC, exits from the price paid) — the comparison that counts now

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 261 / 37 / 0 | 257 | 25% | +0.3233 | -0.1828 | **-0.0587** | -15.0969 | 16.013 (top-ups 111.78) | -19.063 | 4 | 0 |
| `m1_random` | 244 / 30 / 4 | 244 | 21% | +0.4206 | -0.1845 | **-0.0555** | -13.5536 | 17.347 (top-ups 110.33) | -16.788 | 0 | 0 |

- Exit reasons: {'stop_loss': 297, 'take_profit': 109, 'no_volume_15m': 95}
- Sells priced by the verified curve formula because Jupiter had no route: 293
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +0.598, m1_random +0.708
- Circuit breakers fired: 16
- Stream gaps logged: 25552

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.
