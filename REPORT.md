# Paper bot check-in (2026-12-29 00:42 UTC)

> PAPER ONLY. Fills = live Jupiter quotes (worse of two, 2 s apart) + measured costs (COST_FACTORS.md).

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 1543 / 253 / 21 | 1541 | 22% | +0.2970 | -0.2071 | **-0.0943** | -145.2727 | 13.735 (top-ups 139.42) | -146.046 | 2 | 0 |
| `m1_random` | 1579 / 192 / 129 | 1577 | 23% | +0.2966 | -0.2074 | **-0.0901** | -142.1232 | 15.504 (top-ups 138.12) | -142.777 | 2 | 0 |

- Exit reasons: {'take_profit': 700, 'stop_loss': 1995, 'no_volume_15m': 422, 'max_hold_60m': 1}
- Sells priced by the verified curve formula because Jupiter had no route: 1563
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +3.665, m1_random +8.491
- Circuit breakers fired: 137
- Stream gaps logged: 148352

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.

## Since amendment B2 (2026-11-24 00:00 UTC, exits from the price paid) — the comparison that counts now

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 561 / 81 / 0 | 559 | 21% | +0.3389 | -0.1939 | **-0.0805** | -45.0010 | 13.735 (top-ups 139.42) | -46.868 | 2 | 0 |
| `m1_random` | 581 / 82 / 14 | 579 | 21% | +0.3825 | -0.1975 | **-0.0743** | -43.0294 | 15.504 (top-ups 138.12) | -43.253 | 2 | 0 |

- Exit reasons: {'stop_loss': 705, 'take_profit': 212, 'no_volume_15m': 221}
- Sells priced by the verified curve formula because Jupiter had no route: 723
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +0.779, m1_random +1.864
- Circuit breakers fired: 41
- Stream gaps logged: 44388

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.
