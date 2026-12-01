# Paper bot check-in (2026-12-01 00:37 UTC)

> PAPER ONLY. Fills = live Jupiter quotes (worse of two, 2 s apart) + measured costs (COST_FACTORS.md).

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 1206 / 202 / 21 | 1206 | 23% | +0.2790 | -0.2092 | **-0.0971** | -117.0742 | 14.241 (top-ups 111.78) | -117.902 | 0 | 0 |
| `m1_random` | 1212 / 140 / 119 | 1211 | 24% | +0.2715 | -0.2083 | **-0.0934** | -113.1268 | 16.839 (top-ups 110.33) | -113.853 | 1 | 0 |

- Exit reasons: {'take_profit': 586, 'stop_loss': 1551, 'no_volume_15m': 279, 'max_hold_60m': 1}
- Sells priced by the verified curve formula because Jupiter had no route: 1090
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +3.386, m1_random +7.315
- Circuit breakers fired: 111
- Stream gaps logged: 125956

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.

## Since amendment B2 (2026-11-24 00:00 UTC, exits from the price paid) — the comparison that counts now

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 224 / 30 / 0 | 224 | 23% | +0.2967 | -0.1846 | **-0.0750** | -16.8025 | 14.241 (top-ups 111.78) | -18.724 | 0 | 0 |
| `m1_random` | 214 / 30 / 4 | 213 | 22% | +0.3683 | -0.1855 | **-0.0659** | -14.0331 | 16.839 (top-ups 110.33) | -14.329 | 1 | 0 |

- Exit reasons: {'stop_loss': 261, 'take_profit': 98, 'no_volume_15m': 78}
- Sells priced by the verified curve formula because Jupiter had no route: 250
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +0.500, m1_random +0.688
- Circuit breakers fired: 15
- Stream gaps logged: 21992

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.
