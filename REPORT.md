# Paper bot check-in (2026-12-31 00:42 UTC)

> PAPER ONLY. Fills = live Jupiter quotes (worse of two, 2 s apart) + measured costs (COST_FACTORS.md).

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 1614 / 265 / 21 | 1611 | 23% | +0.2962 | -0.2057 | **-0.0926** | -149.2103 | 9.515 (top-ups 139.42) | -150.268 | 3 | 0 |
| `m1_random` | 1733 / 212 / 129 | 1732 | 23% | +0.3104 | -0.2054 | **-0.0842** | -145.7808 | 11.786 (top-ups 138.12) | -146.669 | 1 | 0 |

- Exit reasons: {'take_profit': 743, 'stop_loss': 2130, 'no_volume_15m': 469, 'max_hold_60m': 1}
- Sells priced by the verified curve formula because Jupiter had no route: 1715
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +3.840, m1_random +8.846
- Circuit breakers fired: 141
- Stream gaps logged: 161660

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.

## Since amendment B2 (2026-11-24 00:00 UTC, exits from the price paid) — the comparison that counts now

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 632 / 93 / 0 | 629 | 22% | +0.3311 | -0.1917 | **-0.0778** | -48.9386 | 9.515 (top-ups 139.42) | -51.091 | 3 | 0 |
| `m1_random` | 735 / 102 / 14 | 734 | 22% | +0.3960 | -0.1948 | **-0.0636** | -46.6870 | 11.786 (top-ups 138.12) | -47.145 | 1 | 0 |

- Exit reasons: {'stop_loss': 840, 'take_profit': 255, 'no_volume_15m': 268}
- Sells priced by the verified curve formula because Jupiter had no route: 875
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +0.954, m1_random +2.219
- Circuit breakers fired: 45
- Stream gaps logged: 57696

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.
