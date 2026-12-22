# Paper bot check-in (2026-12-22 18:16 UTC)

> PAPER ONLY. Fills = live Jupiter quotes (worse of two, 2 s apart) + measured costs (COST_FACTORS.md).

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 1386 / 230 / 21 | 1384 | 22% | +0.2951 | -0.2060 | **-0.0934** | -129.2152 | 16.514 (top-ups 125.99) | -129.840 | 2 | 0 |
| `m1_random` | 1378 / 157 / 128 | 1377 | 24% | +0.2873 | -0.2085 | **-0.0915** | -126.0075 | 18.296 (top-ups 124.80) | -126.658 | 1 | 0 |

- Exit reasons: {'take_profit': 642, 'stop_loss': 1764, 'no_volume_15m': 354, 'max_hold_60m': 1}
- Sells priced by the verified curve formula because Jupiter had no route: 1327
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +3.617, m1_random +8.021
- Circuit breakers fired: 123
- Stream gaps logged: 132664

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.

## Since amendment B2 (2026-11-24 00:00 UTC, exits from the price paid) — the comparison that counts now

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 404 / 58 / 0 | 402 | 21% | +0.3487 | -0.1848 | **-0.0720** | -28.9435 | 16.514 (top-ups 125.99) | -30.662 | 2 | 0 |
| `m1_random` | 380 / 47 / 13 | 379 | 21% | +0.3897 | -0.1962 | **-0.0710** | -26.9138 | 18.296 (top-ups 124.80) | -27.134 | 1 | 0 |

- Exit reasons: {'stop_loss': 474, 'take_profit': 154, 'no_volume_15m': 153}
- Sells priced by the verified curve formula because Jupiter had no route: 487
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +0.731, m1_random +1.394
- Circuit breakers fired: 27
- Stream gaps logged: 28700

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.
