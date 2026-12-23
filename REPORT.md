# Paper bot check-in (2026-12-23 00:15 UTC)

> PAPER ONLY. Fills = live Jupiter quotes (worse of two, 2 s apart) + measured costs (COST_FACTORS.md).

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 1412 / 233 / 21 | 1410 | 22% | +0.2963 | -0.2066 | **-0.0935** | -131.8774 | 13.586 (top-ups 125.99) | -132.768 | 2 | 0 |
| `m1_random` | 1398 / 158 / 128 | 1398 | 24% | +0.2874 | -0.2092 | **-0.0923** | -129.0691 | 15.339 (top-ups 124.80) | -129.615 | 0 | 0 |

- Exit reasons: {'take_profit': 650, 'stop_loss': 1799, 'no_volume_15m': 358, 'max_hold_60m': 1}
- Sells priced by the verified curve formula because Jupiter had no route: 1354
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +3.618, m1_random +8.172
- Circuit breakers fired: 125
- Stream gaps logged: 133501

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.

## Since amendment B2 (2026-11-24 00:00 UTC, exits from the price paid) — the comparison that counts now

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 430 / 61 / 0 | 428 | 21% | +0.3491 | -0.1881 | **-0.0738** | -31.6057 | 13.586 (top-ups 125.99) | -33.591 | 2 | 0 |
| `m1_random` | 400 / 48 / 13 | 400 | 21% | +0.3853 | -0.1991 | **-0.0749** | -29.9753 | 15.339 (top-ups 124.80) | -30.091 | 0 | 0 |

- Exit reasons: {'stop_loss': 509, 'take_profit': 162, 'no_volume_15m': 157}
- Sells priced by the verified curve formula because Jupiter had no route: 514
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +0.732, m1_random +1.545
- Circuit breakers fired: 29
- Stream gaps logged: 29537

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.
