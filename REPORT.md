# Paper bot check-in (2026-12-24 00:01 UTC)

> PAPER ONLY. Fills = live Jupiter quotes (worse of two, 2 s apart) + measured costs (COST_FACTORS.md).

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 1417 / 233 / 21 | 1416 | 23% | +0.2961 | -0.2068 | **-0.0935** | -132.3852 | 13.590 (top-ups 125.99) | -132.768 | 1 | 0 |
| `m1_random` | 1405 / 161 / 129 | 1405 | 23% | +0.2874 | -0.2095 | **-0.0928** | -130.3507 | 14.050 (top-ups 124.80) | -130.904 | 0 | 0 |

- Exit reasons: {'take_profit': 652, 'stop_loss': 1808, 'no_volume_15m': 360, 'max_hold_60m': 1}
- Sells priced by the verified curve formula because Jupiter had no route: 1358
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +3.641, m1_random +8.179
- Circuit breakers fired: 126
- Stream gaps logged: 134035

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.

## Since amendment B2 (2026-11-24 00:00 UTC, exits from the price paid) — the comparison that counts now

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 435 / 61 / 0 | 434 | 21% | +0.3475 | -0.1890 | **-0.0740** | -32.1136 | 13.590 (top-ups 125.99) | -33.591 | 1 | 0 |
| `m1_random` | 407 / 51 / 14 | 407 | 21% | +0.3841 | -0.2003 | **-0.0768** | -31.2569 | 14.050 (top-ups 124.80) | -31.380 | 0 | 0 |

- Exit reasons: {'stop_loss': 518, 'take_profit': 164, 'no_volume_15m': 159}
- Sells priced by the verified curve formula because Jupiter had no route: 518
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +0.755, m1_random +1.553
- Circuit breakers fired: 30
- Stream gaps logged: 30071

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.
