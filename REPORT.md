# Paper bot check-in (2027-01-02 00:11 UTC)

> PAPER ONLY. Fills = live Jupiter quotes (worse of two, 2 s apart) + measured costs (COST_FACTORS.md).

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 1634 / 268 / 21 | 1633 | 22% | +0.2972 | -0.2058 | **-0.0931** | -152.0245 | 6.772 (top-ups 139.42) | -153.082 | 1 | 0 |
| `m1_random` | 1750 / 213 / 129 | 1749 | 23% | +0.3098 | -0.2057 | **-0.0855** | -149.4891 | 8.106 (top-ups 138.12) | -150.175 | 1 | 0 |

- Exit reasons: {'take_profit': 747, 'stop_loss': 2157, 'no_volume_15m': 477, 'max_hold_60m': 1}
- Sells priced by the verified curve formula because Jupiter had no route: 1741
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +3.843, m1_random +8.859
- Circuit breakers fired: 145
- Stream gaps logged: 181327

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.

## Since amendment B2 (2026-11-24 00:00 UTC, exits from the price paid) — the comparison that counts now

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 652 / 96 / 0 | 651 | 22% | +0.3331 | -0.1925 | **-0.0795** | -51.7528 | 6.772 (top-ups 139.42) | -53.904 | 1 | 0 |
| `m1_random` | 752 / 103 / 14 | 751 | 22% | +0.3940 | -0.1959 | **-0.0671** | -50.3953 | 8.106 (top-ups 138.12) | -50.651 | 1 | 0 |

- Exit reasons: {'stop_loss': 867, 'take_profit': 259, 'no_volume_15m': 276}
- Sells priced by the verified curve formula because Jupiter had no route: 901
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +0.957, m1_random +2.232
- Circuit breakers fired: 49
- Stream gaps logged: 77363

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.
