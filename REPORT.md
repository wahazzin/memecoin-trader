# Paper bot check-in (2027-01-02 00:06 UTC)

> PAPER ONLY. Fills = live Jupiter quotes (worse of two, 2 s apart) + measured costs (COST_FACTORS.md).

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 1634 / 268 / 21 | 1633 | 22% | +0.2972 | -0.2058 | **-0.0931** | -152.0245 | 6.700 (top-ups 139.42) | -153.082 | 1 | 0 |
| `m1_random` | 1748 / 213 / 129 | 1747 | 23% | +0.3104 | -0.2056 | **-0.0854** | -149.1296 | 8.441 (top-ups 138.12) | -149.839 | 1 | 0 |

- Exit reasons: {'take_profit': 746, 'stop_loss': 2156, 'no_volume_15m': 477, 'max_hold_60m': 1}
- Sells priced by the verified curve formula because Jupiter had no route: 1740
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +3.843, m1_random +8.859
- Circuit breakers fired: 145
- Stream gaps logged: 181262

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.

## Since amendment B2 (2026-11-24 00:00 UTC, exits from the price paid) — the comparison that counts now

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 652 / 96 / 0 | 651 | 22% | +0.3331 | -0.1925 | **-0.0795** | -51.7528 | 6.700 (top-ups 139.42) | -53.904 | 1 | 0 |
| `m1_random` | 750 / 103 / 14 | 749 | 22% | +0.3960 | -0.1955 | **-0.0668** | -50.0358 | 8.441 (top-ups 138.12) | -50.315 | 1 | 0 |

- Exit reasons: {'stop_loss': 866, 'take_profit': 258, 'no_volume_15m': 276}
- Sells priced by the verified curve formula because Jupiter had no route: 900
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +0.957, m1_random +2.232
- Circuit breakers fired: 49
- Stream gaps logged: 77298

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.
