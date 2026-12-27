# Paper bot check-in (2026-12-27 20:00 UTC)

> PAPER ONLY. Fills = live Jupiter quotes (worse of two, 2 s apart) + measured costs (COST_FACTORS.md).

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 1460 / 240 / 21 | 1460 | 22% | +0.2937 | -0.2060 | **-0.0951** | -138.8536 | 6.572 (top-ups 125.99) | -139.787 | 0 | 0 |
| `m1_random` | 1516 / 182 / 129 | 1516 | 23% | +0.2917 | -0.2078 | **-0.0908** | -137.6791 | 6.673 (top-ups 124.80) | -138.283 | 0 | 0 |

- Exit reasons: {'take_profit': 677, 'stop_loss': 1901, 'no_volume_15m': 397, 'max_hold_60m': 1}
- Sells priced by the verified curve formula because Jupiter had no route: 1462
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +3.643, m1_random +8.436
- Circuit breakers fired: 134
- Stream gaps logged: 142992

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.

## Since amendment B2 (2026-11-24 00:00 UTC, exits from the price paid) — the comparison that counts now

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 478 / 68 / 0 | 478 | 21% | +0.3367 | -0.1884 | **-0.0807** | -38.5819 | 6.572 (top-ups 125.99) | -40.610 | 0 | 0 |
| `m1_random` | 518 / 72 / 14 | 518 | 21% | +0.3763 | -0.1974 | **-0.0745** | -38.5853 | 6.673 (top-ups 124.80) | -38.759 | 0 | 0 |

- Exit reasons: {'stop_loss': 611, 'take_profit': 189, 'no_volume_15m': 196}
- Sells priced by the verified curve formula because Jupiter had no route: 622
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +0.757, m1_random +1.809
- Circuit breakers fired: 38
- Stream gaps logged: 39028

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.
