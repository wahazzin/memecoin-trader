# Paper bot check-in (2026-12-06 00:03 UTC)

> PAPER ONLY. Fills = live Jupiter quotes (worse of two, 2 s apart) + measured costs (COST_FACTORS.md).

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 1321 / 220 / 21 | 1319 | 23% | +0.2885 | -0.2069 | **-0.0946** | -124.7436 | 7.075 (top-ups 111.78) | -125.069 | 2 | 0 |
| `m1_random` | 1345 / 153 / 125 | 1345 | 24% | +0.2851 | -0.2092 | **-0.0916** | -123.1989 | 6.696 (top-ups 110.33) | -123.788 | 0 | 0 |

- Exit reasons: {'take_profit': 625, 'stop_loss': 1705, 'no_volume_15m': 333, 'max_hold_60m': 1}
- Sells priced by the verified curve formula because Jupiter had no route: 1250
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +3.590, m1_random +7.814
- Circuit breakers fired: 120
- Stream gaps logged: 132506

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.

## Since amendment B2 (2026-11-24 00:00 UTC, exits from the price paid) — the comparison that counts now

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 339 / 48 / 0 | 337 | 22% | +0.3302 | -0.1840 | **-0.0726** | -24.4719 | 7.075 (top-ups 111.78) | -25.892 | 2 | 0 |
| `m1_random` | 347 / 43 / 10 | 347 | 22% | +0.3875 | -0.1976 | **-0.0695** | -24.1052 | 6.696 (top-ups 110.33) | -24.264 | 0 | 0 |

- Exit reasons: {'stop_loss': 415, 'take_profit': 137, 'no_volume_15m': 132}
- Sells priced by the verified curve formula because Jupiter had no route: 410
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +0.704, m1_random +1.187
- Circuit breakers fired: 24
- Stream gaps logged: 28542

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.
