# Paper bot check-in (2026-12-30 00:02 UTC)

> PAPER ONLY. Fills = live Jupiter quotes (worse of two, 2 s apart) + measured costs (COST_FACTORS.md).

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 1550 / 254 / 21 | 1549 | 22% | +0.2969 | -0.2070 | **-0.0941** | -145.7905 | 13.740 (top-ups 139.42) | -146.046 | 1 | 0 |
| `m1_random` | 1675 / 199 / 129 | 1675 | 23% | +0.3089 | -0.2052 | **-0.0852** | -142.6731 | 14.287 (top-ups 138.12) | -144.000 | 0 | 0 |

- Exit reasons: {'take_profit': 715, 'stop_loss': 2062, 'no_volume_15m': 446, 'max_hold_60m': 1}
- Sells priced by the verified curve formula because Jupiter had no route: 1628
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +3.714, m1_random +8.705
- Circuit breakers fired: 138
- Stream gaps logged: 153653

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.

## Since amendment B2 (2026-11-24 00:00 UTC, exits from the price paid) — the comparison that counts now

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 568 / 82 / 0 | 567 | 21% | +0.3378 | -0.1937 | **-0.0803** | -45.5188 | 13.740 (top-ups 139.42) | -46.868 | 1 | 0 |
| `m1_random` | 677 / 89 / 14 | 677 | 22% | +0.4014 | -0.1935 | **-0.0644** | -43.5793 | 14.287 (top-ups 138.12) | -44.476 | 0 | 0 |

- Exit reasons: {'stop_loss': 772, 'take_profit': 227, 'no_volume_15m': 245}
- Sells priced by the verified curve formula because Jupiter had no route: 788
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +0.828, m1_random +2.078
- Circuit breakers fired: 42
- Stream gaps logged: 49689

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.
