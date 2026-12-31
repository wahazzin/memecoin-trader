# Paper bot check-in (2026-12-31 00:00 UTC)

> PAPER ONLY. Fills = live Jupiter quotes (worse of two, 2 s apart) + measured costs (COST_FACTORS.md).

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 1576 / 258 / 21 | 1576 | 22% | +0.2964 | -0.2062 | **-0.0936** | -147.5719 | 11.237 (top-ups 139.42) | -148.555 | 0 | 0 |
| `m1_random` | 1715 / 212 / 129 | 1715 | 23% | +0.3121 | -0.2056 | **-0.0848** | -145.4867 | 12.050 (top-ups 138.12) | -146.233 | 0 | 0 |

- Exit reasons: {'take_profit': 727, 'stop_loss': 2106, 'no_volume_15m': 457, 'max_hold_60m': 1}
- Sells priced by the verified curve formula because Jupiter had no route: 1677
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +3.714, m1_random +8.831
- Circuit breakers fired: 140
- Stream gaps logged: 161248

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.

## Since amendment B2 (2026-11-24 00:00 UTC, exits from the price paid) — the comparison that counts now

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 594 / 86 / 0 | 594 | 21% | +0.3345 | -0.1923 | **-0.0796** | -47.3002 | 11.237 (top-ups 139.42) | -49.377 | 0 | 0 |
| `m1_random` | 717 / 102 / 14 | 717 | 22% | +0.4042 | -0.1951 | **-0.0647** | -46.3930 | 12.050 (top-ups 138.12) | -46.709 | 0 | 0 |

- Exit reasons: {'stop_loss': 816, 'take_profit': 239, 'no_volume_15m': 256}
- Sells priced by the verified curve formula because Jupiter had no route: 837
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +0.828, m1_random +2.205
- Circuit breakers fired: 44
- Stream gaps logged: 57284

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.
