# Paper bot check-in (2026-12-27 00:25 UTC)

> PAPER ONLY. Fills = live Jupiter quotes (worse of two, 2 s apart) + measured costs (COST_FACTORS.md).

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 1460 / 240 / 21 | 1460 | 22% | +0.2937 | -0.2060 | **-0.0951** | -138.8536 | 6.572 (top-ups 125.99) | -139.787 | 0 | 0 |
| `m1_random` | 1516 / 182 / 129 | 1515 | 23% | +0.2917 | -0.2079 | **-0.0909** | -137.6576 | 6.671 (top-ups 124.80) | -138.283 | 1 | 0 |

- Exit reasons: {'take_profit': 677, 'stop_loss': 1901, 'no_volume_15m': 396, 'max_hold_60m': 1}
- Sells priced by the verified curve formula because Jupiter had no route: 1461
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +3.643, m1_random +8.436
- Circuit breakers fired: 134
- Stream gaps logged: 140458

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.

## Since amendment B2 (2026-11-24 00:00 UTC, exits from the price paid) — the comparison that counts now

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 478 / 68 / 0 | 478 | 21% | +0.3367 | -0.1884 | **-0.0807** | -38.5819 | 6.572 (top-ups 125.99) | -40.610 | 0 | 0 |
| `m1_random` | 518 / 72 / 14 | 517 | 21% | +0.3763 | -0.1979 | **-0.0746** | -38.5639 | 6.671 (top-ups 124.80) | -38.759 | 1 | 0 |

- Exit reasons: {'stop_loss': 611, 'take_profit': 189, 'no_volume_15m': 195}
- Sells priced by the verified curve formula because Jupiter had no route: 621
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +0.757, m1_random +1.809
- Circuit breakers fired: 38
- Stream gaps logged: 36494

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.
