# Paper bot check-in (2026-12-02 00:43 UTC)

> PAPER ONLY. Fills = live Jupiter quotes (worse of two, 2 s apart) + measured costs (COST_FACTORS.md).

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 1265 / 213 / 21 | 1258 | 23% | +0.2843 | -0.2083 | **-0.0940** | -118.2259 | 13.282 (top-ups 111.78) | -118.860 | 7 | 0 |
| `m1_random` | 1248 / 140 / 119 | 1248 | 24% | +0.2834 | -0.2080 | **-0.0910** | -113.5941 | 16.392 (top-ups 110.33) | -116.312 | 0 | 0 |

- Exit reasons: {'take_profit': 603, 'stop_loss': 1605, 'no_volume_15m': 297, 'max_hold_60m': 1}
- Sells priced by the verified curve formula because Jupiter had no route: 1152
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +3.501, m1_random +7.336
- Circuit breakers fired: 112
- Stream gaps logged: 129564

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.

## Since amendment B2 (2026-11-24 00:00 UTC, exits from the price paid) — the comparison that counts now

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 283 / 41 / 0 | 276 | 24% | +0.3159 | -0.1848 | **-0.0651** | -17.9542 | 13.282 (top-ups 111.78) | -19.682 | 7 | 0 |
| `m1_random` | 250 / 30 / 4 | 250 | 21% | +0.4223 | -0.1872 | **-0.0580** | -14.5004 | 16.392 (top-ups 110.33) | -16.788 | 0 | 0 |

- Exit reasons: {'stop_loss': 315, 'take_profit': 115, 'no_volume_15m': 96}
- Sells priced by the verified curve formula because Jupiter had no route: 312
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +0.615, m1_random +0.709
- Circuit breakers fired: 16
- Stream gaps logged: 25600

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.
