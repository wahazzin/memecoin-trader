# Paper bot check-in (2027-01-02 00:53 UTC)

> PAPER ONLY. Fills = live Jupiter quotes (worse of two, 2 s apart) + measured costs (COST_FACTORS.md).

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 1634 / 268 / 21 | 1634 | 22% | +0.2972 | -0.2057 | **-0.0931** | -152.0486 | 6.748 (top-ups 139.42) | -153.082 | 0 | 0 |
| `m1_random` | 1757 / 213 / 129 | 1756 | 23% | +0.3098 | -0.2054 | **-0.0854** | -150.0025 | 7.571 (top-ups 138.12) | -150.710 | 1 | 0 |

- Exit reasons: {'take_profit': 748, 'stop_loss': 2160, 'no_volume_15m': 481, 'max_hold_60m': 1}
- Sells priced by the verified curve formula because Jupiter had no route: 1746
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +3.843, m1_random +8.986
- Circuit breakers fired: 145
- Stream gaps logged: 181881

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.

## Since amendment B2 (2026-11-24 00:00 UTC, exits from the price paid) — the comparison that counts now

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 652 / 96 / 0 | 652 | 21% | +0.3331 | -0.1922 | **-0.0794** | -51.7769 | 6.748 (top-ups 139.42) | -53.904 | 0 | 0 |
| `m1_random` | 759 / 103 / 14 | 758 | 22% | +0.3933 | -0.1953 | **-0.0672** | -50.9087 | 7.571 (top-ups 138.12) | -51.186 | 1 | 0 |

- Exit reasons: {'stop_loss': 870, 'take_profit': 260, 'no_volume_15m': 280}
- Sells priced by the verified curve formula because Jupiter had no route: 906
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +0.957, m1_random +2.360
- Circuit breakers fired: 49
- Stream gaps logged: 77919

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.
