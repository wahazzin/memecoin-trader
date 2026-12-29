# Paper bot check-in (2026-12-29 00:32 UTC)

> PAPER ONLY. Fills = live Jupiter quotes (worse of two, 2 s apart) + measured costs (COST_FACTORS.md).

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 1540 / 251 / 21 | 1534 | 22% | +0.2979 | -0.2076 | **-0.0943** | -144.6406 | 15.080 (top-ups 139.42) | -144.701 | 6 | 0 |
| `m1_random` | 1576 / 192 / 129 | 1576 | 23% | +0.2966 | -0.2075 | **-0.0901** | -142.0439 | 15.605 (top-ups 138.12) | -142.676 | 0 | 0 |

- Exit reasons: {'take_profit': 699, 'stop_loss': 1992, 'no_volume_15m': 418, 'max_hold_60m': 1}
- Sells priced by the verified curve formula because Jupiter had no route: 1557
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +3.661, m1_random +8.491
- Circuit breakers fired: 136
- Stream gaps logged: 148324

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.

## Since amendment B2 (2026-11-24 00:00 UTC, exits from the price paid) — the comparison that counts now

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 558 / 79 / 0 | 552 | 21% | +0.3416 | -0.1951 | **-0.0804** | -44.3689 | 15.080 (top-ups 139.42) | -45.524 | 6 | 0 |
| `m1_random` | 578 / 82 / 14 | 578 | 21% | +0.3825 | -0.1978 | **-0.0743** | -42.9501 | 15.605 (top-ups 138.12) | -43.152 | 0 | 0 |

- Exit reasons: {'stop_loss': 702, 'take_profit': 211, 'no_volume_15m': 217}
- Sells priced by the verified curve formula because Jupiter had no route: 717
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +0.775, m1_random +1.864
- Circuit breakers fired: 40
- Stream gaps logged: 44360

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.
