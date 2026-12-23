# Paper bot check-in (2026-12-23 00:25 UTC)

> PAPER ONLY. Fills = live Jupiter quotes (worse of two, 2 s apart) + measured costs (COST_FACTORS.md).

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 1412 / 233 / 21 | 1412 | 23% | +0.2955 | -0.2064 | **-0.0934** | -131.8634 | 13.590 (top-ups 125.99) | -132.768 | 0 | 0 |
| `m1_random` | 1402 / 160 / 129 | 1402 | 24% | +0.2874 | -0.2093 | **-0.0924** | -129.5284 | 14.878 (top-ups 124.80) | -130.076 | 0 | 0 |

- Exit reasons: {'take_profit': 651, 'stop_loss': 1802, 'no_volume_15m': 360, 'max_hold_60m': 1}
- Sells priced by the verified curve formula because Jupiter had no route: 1357
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +3.618, m1_random +8.172
- Circuit breakers fired: 125
- Stream gaps logged: 133501

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.

## Since amendment B2 (2026-11-24 00:00 UTC, exits from the price paid) — the comparison that counts now

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 430 / 61 / 0 | 430 | 21% | +0.3459 | -0.1876 | **-0.0735** | -31.5917 | 13.590 (top-ups 125.99) | -33.591 | 0 | 0 |
| `m1_random` | 404 / 50 / 14 | 404 | 21% | +0.3841 | -0.1996 | **-0.0753** | -30.4346 | 14.878 (top-ups 124.80) | -30.552 | 0 | 0 |

- Exit reasons: {'stop_loss': 512, 'take_profit': 163, 'no_volume_15m': 159}
- Sells priced by the verified curve formula because Jupiter had no route: 517
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +0.732, m1_random +1.545
- Circuit breakers fired: 29
- Stream gaps logged: 29537

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.
