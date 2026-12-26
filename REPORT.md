# Paper bot check-in (2026-12-26 00:02 UTC)

> PAPER ONLY. Fills = live Jupiter quotes (worse of two, 2 s apart) + measured costs (COST_FACTORS.md).

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 1444 / 236 / 21 | 1443 | 22% | +0.2953 | -0.2067 | **-0.0947** | -136.6364 | 9.634 (top-ups 125.99) | -136.733 | 1 | 0 |
| `m1_random` | 1488 / 178 / 129 | 1487 | 24% | +0.2922 | -0.2084 | **-0.0906** | -134.7094 | 9.658 (top-ups 124.80) | -135.300 | 1 | 0 |

- Exit reasons: {'take_profit': 671, 'stop_loss': 1873, 'no_volume_15m': 385, 'max_hold_60m': 1}
- Sells priced by the verified curve formula because Jupiter had no route: 1434
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +3.643, m1_random +8.385
- Circuit breakers fired: 130
- Stream gaps logged: 136935

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.

## Since amendment B2 (2026-11-24 00:00 UTC, exits from the price paid) — the comparison that counts now

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 462 / 64 / 0 | 461 | 21% | +0.3430 | -0.1898 | **-0.0789** | -36.3647 | 9.634 (top-ups 125.99) | -37.555 | 1 | 0 |
| `m1_random` | 490 / 68 / 14 | 489 | 22% | +0.3817 | -0.1986 | **-0.0728** | -35.6157 | 9.658 (top-ups 124.80) | -35.776 | 1 | 0 |

- Exit reasons: {'stop_loss': 583, 'take_profit': 183, 'no_volume_15m': 184}
- Sells priced by the verified curve formula because Jupiter had no route: 594
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +0.757, m1_random +1.758
- Circuit breakers fired: 34
- Stream gaps logged: 32971

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.
