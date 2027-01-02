# Paper bot check-in (2027-01-02 00:22 UTC)

> PAPER ONLY. Fills = live Jupiter quotes (worse of two, 2 s apart) + measured costs (COST_FACTORS.md).

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 1634 / 268 / 21 | 1634 | 22% | +0.2972 | -0.2057 | **-0.0931** | -152.0486 | 6.748 (top-ups 139.42) | -153.082 | 0 | 0 |
| `m1_random` | 1751 / 213 / 129 | 1750 | 23% | +0.3098 | -0.2056 | **-0.0854** | -149.5108 | 8.064 (top-ups 138.12) | -150.217 | 1 | 0 |

- Exit reasons: {'take_profit': 747, 'stop_loss': 2157, 'no_volume_15m': 479, 'max_hold_60m': 1}
- Sells priced by the verified curve formula because Jupiter had no route: 1743
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +3.843, m1_random +8.859
- Circuit breakers fired: 145
- Stream gaps logged: 181462

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.

## Since amendment B2 (2026-11-24 00:00 UTC, exits from the price paid) — the comparison that counts now

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 652 / 96 / 0 | 652 | 21% | +0.3331 | -0.1922 | **-0.0794** | -51.7769 | 6.748 (top-ups 139.42) | -53.904 | 0 | 0 |
| `m1_random` | 753 / 103 / 14 | 752 | 22% | +0.3940 | -0.1956 | **-0.0670** | -50.4170 | 8.064 (top-ups 138.12) | -50.693 | 1 | 0 |

- Exit reasons: {'stop_loss': 867, 'take_profit': 259, 'no_volume_15m': 278}
- Sells priced by the verified curve formula because Jupiter had no route: 903
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +0.957, m1_random +2.232
- Circuit breakers fired: 49
- Stream gaps logged: 77498

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.
