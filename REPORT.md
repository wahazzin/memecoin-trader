# Paper bot check-in (2026-12-29 02:26 UTC)

> PAPER ONLY. Fills = live Jupiter quotes (worse of two, 2 s apart) + measured costs (COST_FACTORS.md).

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 1543 / 253 / 21 | 1543 | 22% | +0.2968 | -0.2070 | **-0.0940** | -145.0885 | 13.740 (top-ups 139.42) | -146.046 | 0 | 0 |
| `m1_random` | 1628 / 196 / 129 | 1627 | 23% | +0.3068 | -0.2062 | **-0.0874** | -142.1232 | 15.354 (top-ups 138.12) | -143.373 | 1 | 0 |

- Exit reasons: {'take_profit': 707, 'stop_loss': 2026, 'no_volume_15m': 436, 'max_hold_60m': 1}
- Sells priced by the verified curve formula because Jupiter had no route: 1594
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +3.665, m1_random +8.661
- Circuit breakers fired: 137
- Stream gaps logged: 148532

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.

## Since amendment B2 (2026-11-24 00:00 UTC, exits from the price paid) — the comparison that counts now

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 561 / 81 / 0 | 561 | 21% | +0.3377 | -0.1935 | **-0.0799** | -44.8168 | 13.740 (top-ups 139.42) | -46.868 | 0 | 0 |
| `m1_random` | 630 / 86 / 14 | 629 | 21% | +0.4049 | -0.1953 | **-0.0684** | -43.0294 | 15.354 (top-ups 138.12) | -43.849 | 1 | 0 |

- Exit reasons: {'stop_loss': 736, 'take_profit': 219, 'no_volume_15m': 235}
- Sells priced by the verified curve formula because Jupiter had no route: 754
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +0.779, m1_random +2.034
- Circuit breakers fired: 41
- Stream gaps logged: 44568

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.
