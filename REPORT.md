# Paper bot check-in (2026-12-04 00:17 UTC)

> PAPER ONLY. Fills = live Jupiter quotes (worse of two, 2 s apart) + measured costs (COST_FACTORS.md).

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 1311 / 219 / 21 | 1307 | 23% | +0.2885 | -0.2073 | **-0.0939** | -122.7124 | 8.390 (top-ups 111.78) | -123.753 | 4 | 0 |
| `m1_random` | 1304 / 146 / 124 | 1302 | 23% | +0.2832 | -0.2081 | **-0.0930** | -121.1245 | 9.272 (top-ups 110.33) | -121.211 | 2 | 0 |

- Exit reasons: {'take_profit': 616, 'stop_loss': 1672, 'no_volume_15m': 320, 'max_hold_60m': 1}
- Sells priced by the verified curve formula because Jupiter had no route: 1221
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +3.568, m1_random +7.451
- Circuit breakers fired: 117
- Stream gaps logged: 131430

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.

## Since amendment B2 (2026-11-24 00:00 UTC, exits from the price paid) — the comparison that counts now

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 329 / 47 / 0 | 325 | 22% | +0.3302 | -0.1847 | **-0.0690** | -22.4407 | 8.390 (top-ups 111.78) | -24.575 | 4 | 0 |
| `m1_random` | 306 / 36 / 9 | 304 | 20% | +0.4032 | -0.1919 | **-0.0725** | -22.0307 | 9.272 (top-ups 110.33) | -21.687 | 2 | 0 |

- Exit reasons: {'stop_loss': 382, 'take_profit': 128, 'no_volume_15m': 119}
- Sells priced by the verified curve formula because Jupiter had no route: 381
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +0.682, m1_random +0.824
- Circuit breakers fired: 21
- Stream gaps logged: 27466

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.
