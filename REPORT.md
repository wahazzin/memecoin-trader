# Paper bot check-in (2027-01-02 04:46 UTC)

> PAPER ONLY. Fills = live Jupiter quotes (worse of two, 2 s apart) + measured costs (COST_FACTORS.md).

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 1634 / 268 / 21 | 1634 | 22% | +0.2972 | -0.2057 | **-0.0931** | -152.0486 | 6.748 (top-ups 139.42) | -153.082 | 0 | 0 |
| `m1_random` | 1759 / 213 / 129 | 1759 | 23% | +0.3098 | -0.2054 | **-0.0856** | -150.5567 | 7.037 (top-ups 138.12) | -151.244 | 0 | 0 |

- Exit reasons: {'take_profit': 748, 'stop_loss': 2162, 'no_volume_15m': 482, 'max_hold_60m': 1}
- Sells priced by the verified curve formula because Jupiter had no route: 1747
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +3.843, m1_random +9.031
- Circuit breakers fired: 146
- Stream gaps logged: 184375

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.

## Since amendment B2 (2026-11-24 00:00 UTC, exits from the price paid) — the comparison that counts now

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 652 / 96 / 0 | 652 | 21% | +0.3331 | -0.1922 | **-0.0794** | -51.7769 | 6.748 (top-ups 139.42) | -53.904 | 0 | 0 |
| `m1_random` | 761 / 103 / 14 | 761 | 22% | +0.3933 | -0.1952 | **-0.0676** | -51.4629 | 7.037 (top-ups 138.12) | -51.720 | 0 | 0 |

- Exit reasons: {'stop_loss': 872, 'take_profit': 260, 'no_volume_15m': 281}
- Sells priced by the verified curve formula because Jupiter had no route: 907
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +0.957, m1_random +2.404
- Circuit breakers fired: 50
- Stream gaps logged: 80411

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.
