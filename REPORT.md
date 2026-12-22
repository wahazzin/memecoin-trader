# Paper bot check-in (2026-12-22 18:22 UTC)

> PAPER ONLY. Fills = live Jupiter quotes (worse of two, 2 s apart) + measured costs (COST_FACTORS.md).

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 1386 / 230 / 21 | 1386 | 23% | +0.2941 | -0.2060 | **-0.0930** | -128.9452 | 16.516 (top-ups 125.99) | -129.840 | 0 | 0 |
| `m1_random` | 1382 / 157 / 128 | 1381 | 24% | +0.2871 | -0.2086 | **-0.0912** | -125.9270 | 18.564 (top-ups 124.80) | -126.658 | 1 | 0 |

- Exit reasons: {'take_profit': 643, 'stop_loss': 1766, 'no_volume_15m': 357, 'max_hold_60m': 1}
- Sells priced by the verified curve formula because Jupiter had no route: 1331
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +3.617, m1_random +8.021
- Circuit breakers fired: 123
- Stream gaps logged: 132676

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.

## Since amendment B2 (2026-11-24 00:00 UTC, exits from the price paid) — the comparison that counts now

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 404 / 58 / 0 | 404 | 22% | +0.3438 | -0.1848 | **-0.0710** | -28.6735 | 16.516 (top-ups 125.99) | -30.662 | 0 | 0 |
| `m1_random` | 384 / 47 / 13 | 383 | 22% | +0.3867 | -0.1964 | **-0.0701** | -26.8333 | 18.564 (top-ups 124.80) | -27.134 | 1 | 0 |

- Exit reasons: {'stop_loss': 476, 'take_profit': 155, 'no_volume_15m': 156}
- Sells priced by the verified curve formula because Jupiter had no route: 491
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +0.731, m1_random +1.394
- Circuit breakers fired: 27
- Stream gaps logged: 28712

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.
