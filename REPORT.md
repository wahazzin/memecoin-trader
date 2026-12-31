# Paper bot check-in (2026-12-31 00:37 UTC)

> PAPER ONLY. Fills = live Jupiter quotes (worse of two, 2 s apart) + measured costs (COST_FACTORS.md).

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 1614 / 265 / 21 | 1611 | 23% | +0.2962 | -0.2057 | **-0.0926** | -149.2103 | 9.513 (top-ups 139.42) | -150.268 | 3 | 0 |
| `m1_random` | 1731 / 212 / 129 | 1730 | 23% | +0.3103 | -0.2053 | **-0.0843** | -145.8926 | 11.612 (top-ups 138.12) | -146.669 | 1 | 0 |

- Exit reasons: {'take_profit': 742, 'stop_loss': 2129, 'no_volume_15m': 469, 'max_hold_60m': 1}
- Sells priced by the verified curve formula because Jupiter had no route: 1713
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +3.840, m1_random +8.846
- Circuit breakers fired: 141
- Stream gaps logged: 161598

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.

## Since amendment B2 (2026-11-24 00:00 UTC, exits from the price paid) — the comparison that counts now

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 632 / 93 / 0 | 629 | 22% | +0.3311 | -0.1917 | **-0.0778** | -48.9386 | 9.513 (top-ups 139.42) | -51.091 | 3 | 0 |
| `m1_random` | 733 / 102 / 14 | 732 | 22% | +0.3961 | -0.1947 | **-0.0639** | -46.7989 | 11.612 (top-ups 138.12) | -47.145 | 1 | 0 |

- Exit reasons: {'stop_loss': 839, 'take_profit': 254, 'no_volume_15m': 268}
- Sells priced by the verified curve formula because Jupiter had no route: 873
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +0.954, m1_random +2.219
- Circuit breakers fired: 45
- Stream gaps logged: 57634

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.
