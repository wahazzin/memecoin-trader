# Paper bot check-in (2026-12-27 00:19 UTC)

> PAPER ONLY. Fills = live Jupiter quotes (worse of two, 2 s apart) + measured costs (COST_FACTORS.md).

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 1460 / 240 / 21 | 1460 | 22% | +0.2937 | -0.2060 | **-0.0951** | -138.8536 | 6.572 (top-ups 125.99) | -139.787 | 0 | 0 |
| `m1_random` | 1515 / 182 / 129 | 1514 | 23% | +0.2917 | -0.2077 | **-0.0906** | -137.1888 | 7.143 (top-ups 124.80) | -137.811 | 1 | 0 |

- Exit reasons: {'take_profit': 677, 'stop_loss': 1900, 'no_volume_15m': 396, 'max_hold_60m': 1}
- Sells priced by the verified curve formula because Jupiter had no route: 1461
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +3.643, m1_random +8.436
- Circuit breakers fired: 133
- Stream gaps logged: 140451

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.

## Since amendment B2 (2026-11-24 00:00 UTC, exits from the price paid) — the comparison that counts now

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 478 / 68 / 0 | 478 | 21% | +0.3367 | -0.1884 | **-0.0807** | -38.5819 | 6.572 (top-ups 125.99) | -40.610 | 0 | 0 |
| `m1_random` | 517 / 72 / 14 | 516 | 22% | +0.3763 | -0.1972 | **-0.0738** | -38.0951 | 7.143 (top-ups 124.80) | -38.287 | 1 | 0 |

- Exit reasons: {'stop_loss': 610, 'take_profit': 189, 'no_volume_15m': 195}
- Sells priced by the verified curve formula because Jupiter had no route: 621
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +0.757, m1_random +1.809
- Circuit breakers fired: 37
- Stream gaps logged: 36487

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.
