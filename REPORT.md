# Paper bot check-in (2026-12-23 00:05 UTC)

> PAPER ONLY. Fills = live Jupiter quotes (worse of two, 2 s apart) + measured costs (COST_FACTORS.md).

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 1406 / 233 / 21 | 1403 | 23% | +0.2954 | -0.2065 | **-0.0934** | -131.0735 | 15.461 (top-ups 125.99) | -130.893 | 3 | 0 |
| `m1_random` | 1393 / 158 / 128 | 1393 | 24% | +0.2874 | -0.2089 | **-0.0917** | -127.7486 | 16.661 (top-ups 124.80) | -128.293 | 0 | 0 |

- Exit reasons: {'take_profit': 649, 'stop_loss': 1788, 'no_volume_15m': 358, 'max_hold_60m': 1}
- Sells priced by the verified curve formula because Jupiter had no route: 1347
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +3.618, m1_random +8.135
- Circuit breakers fired: 124
- Stream gaps logged: 133501

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.

## Since amendment B2 (2026-11-24 00:00 UTC, exits from the price paid) — the comparison that counts now

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 424 / 61 / 0 | 421 | 21% | +0.3467 | -0.1873 | **-0.0732** | -30.8018 | 15.461 (top-ups 125.99) | -31.716 | 3 | 0 |
| `m1_random` | 395 / 48 / 13 | 395 | 22% | +0.3853 | -0.1981 | **-0.0725** | -28.6548 | 16.661 (top-ups 124.80) | -28.769 | 0 | 0 |

- Exit reasons: {'stop_loss': 498, 'take_profit': 161, 'no_volume_15m': 157}
- Sells priced by the verified curve formula because Jupiter had no route: 507
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +0.732, m1_random +1.508
- Circuit breakers fired: 28
- Stream gaps logged: 29537

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.
