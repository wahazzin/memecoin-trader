# Paper bot check-in (2026-12-31 00:05 UTC)

> PAPER ONLY. Fills = live Jupiter quotes (worse of two, 2 s apart) + measured costs (COST_FACTORS.md).

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 1590 / 259 / 21 | 1583 | 22% | +0.2968 | -0.2066 | **-0.0937** | -148.2903 | 10.828 (top-ups 139.42) | -148.953 | 7 | 0 |
| `m1_random` | 1720 / 212 / 129 | 1719 | 23% | +0.3122 | -0.2053 | **-0.0846** | -145.4118 | 11.948 (top-ups 138.12) | -146.333 | 1 | 0 |

- Exit reasons: {'take_profit': 731, 'stop_loss': 2113, 'no_volume_15m': 457, 'max_hold_60m': 1}
- Sells priced by the verified curve formula because Jupiter had no route: 1683
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +3.730, m1_random +8.831
- Circuit breakers fired: 140
- Stream gaps logged: 161293

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.

## Since amendment B2 (2026-11-24 00:00 UTC, exits from the price paid) — the comparison that counts now

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 608 / 87 / 0 | 601 | 21% | +0.3349 | -0.1933 | **-0.0799** | -48.0187 | 10.828 (top-ups 139.42) | -49.776 | 7 | 0 |
| `m1_random` | 722 / 102 / 14 | 721 | 22% | +0.4037 | -0.1945 | **-0.0642** | -46.3181 | 11.948 (top-ups 138.12) | -46.809 | 1 | 0 |

- Exit reasons: {'stop_loss': 823, 'take_profit': 243, 'no_volume_15m': 256}
- Sells priced by the verified curve formula because Jupiter had no route: 843
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +0.844, m1_random +2.205
- Circuit breakers fired: 44
- Stream gaps logged: 57329

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.
