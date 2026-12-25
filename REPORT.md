# Paper bot check-in (2026-12-25 00:25 UTC)

> PAPER ONLY. Fills = live Jupiter quotes (worse of two, 2 s apart) + measured costs (COST_FACTORS.md).

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 1440 / 236 / 21 | 1440 | 22% | +0.2953 | -0.2065 | **-0.0943** | -135.8010 | 9.624 (top-ups 125.99) | -136.733 | 0 | 0 |
| `m1_random` | 1478 / 177 / 129 | 1476 | 24% | +0.2922 | -0.2086 | **-0.0902** | -133.0641 | 11.615 (top-ups 124.80) | -133.339 | 2 | 0 |

- Exit reasons: {'take_profit': 670, 'stop_loss': 1864, 'no_volume_15m': 381, 'max_hold_60m': 1}
- Sells priced by the verified curve formula because Jupiter had no route: 1424
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +3.643, m1_random +8.363
- Circuit breakers fired: 129
- Stream gaps logged: 135190

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.

## Since amendment B2 (2026-11-24 00:00 UTC, exits from the price paid) — the comparison that counts now

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 458 / 64 / 0 | 458 | 21% | +0.3430 | -0.1891 | **-0.0776** | -35.5293 | 9.634 (top-ups 125.99) | -37.555 | 0 | 0 |
| `m1_random` | 480 / 67 / 14 | 478 | 22% | +0.3828 | -0.1988 | **-0.0711** | -33.9703 | 11.254 (top-ups 124.80) | -34.176 | 2 | 0 |

- Exit reasons: {'stop_loss': 574, 'take_profit': 182, 'no_volume_15m': 180}
- Sells priced by the verified curve formula because Jupiter had no route: 584
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +0.757, m1_random +1.737
- Circuit breakers fired: 33
- Stream gaps logged: 31226

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.
