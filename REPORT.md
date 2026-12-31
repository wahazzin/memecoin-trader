# Paper bot check-in (2026-12-31 00:21 UTC)

> PAPER ONLY. Fills = live Jupiter quotes (worse of two, 2 s apart) + measured costs (COST_FACTORS.md).

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 1606 / 263 / 21 | 1599 | 23% | +0.2978 | -0.2061 | **-0.0926** | -148.1472 | 10.659 (top-ups 139.42) | -149.122 | 7 | 0 |
| `m1_random` | 1725 / 212 / 129 | 1724 | 23% | +0.3109 | -0.2052 | **-0.0843** | -145.3120 | 12.066 (top-ups 138.12) | -146.450 | 1 | 0 |

- Exit reasons: {'take_profit': 739, 'stop_loss': 2122, 'no_volume_15m': 461, 'max_hold_60m': 1}
- Sells priced by the verified curve formula because Jupiter had no route: 1697
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +3.840, m1_random +8.844
- Circuit breakers fired: 140
- Stream gaps logged: 161445

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.

## Since amendment B2 (2026-11-24 00:00 UTC, exits from the price paid) — the comparison that counts now

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 624 / 91 / 0 | 617 | 22% | +0.3362 | -0.1924 | **-0.0776** | -47.8756 | 10.659 (top-ups 139.42) | -49.945 | 7 | 0 |
| `m1_random` | 727 / 102 / 14 | 726 | 22% | +0.3987 | -0.1944 | **-0.0637** | -46.2182 | 12.066 (top-ups 138.12) | -46.926 | 1 | 0 |

- Exit reasons: {'stop_loss': 832, 'take_profit': 251, 'no_volume_15m': 260}
- Sells priced by the verified curve formula because Jupiter had no route: 857
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +0.954, m1_random +2.217
- Circuit breakers fired: 44
- Stream gaps logged: 57481

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.
