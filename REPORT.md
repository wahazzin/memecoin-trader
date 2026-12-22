# Paper bot check-in (2026-12-22 18:06 UTC)

> PAPER ONLY. Fills = live Jupiter quotes (worse of two, 2 s apart) + measured costs (COST_FACTORS.md).

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 1386 / 230 / 21 | 1381 | 23% | +0.2951 | -0.2063 | **-0.0934** | -128.9280 | 16.814 (top-ups 125.99) | -129.540 | 5 | 0 |
| `m1_random` | 1374 / 156 / 128 | 1372 | 24% | +0.2878 | -0.2088 | **-0.0915** | -125.6049 | 18.879 (top-ups 124.80) | -126.077 | 2 | 0 |

- Exit reasons: {'take_profit': 642, 'stop_loss': 1760, 'no_volume_15m': 350, 'max_hold_60m': 1}
- Sells priced by the verified curve formula because Jupiter had no route: 1321
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +3.617, m1_random +8.014
- Circuit breakers fired: 123
- Stream gaps logged: 132615

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.

## Since amendment B2 (2026-11-24 00:00 UTC, exits from the price paid) — the comparison that counts now

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 404 / 58 / 0 | 399 | 21% | +0.3487 | -0.1857 | **-0.0718** | -28.6563 | 16.814 (top-ups 125.99) | -30.362 | 5 | 0 |
| `m1_random` | 376 / 46 / 13 | 374 | 21% | +0.3929 | -0.1971 | **-0.0709** | -26.5112 | 18.879 (top-ups 124.80) | -26.553 | 2 | 0 |

- Exit reasons: {'stop_loss': 470, 'take_profit': 154, 'no_volume_15m': 149}
- Sells priced by the verified curve formula because Jupiter had no route: 481
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +0.731, m1_random +1.387
- Circuit breakers fired: 27
- Stream gaps logged: 28651

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.
