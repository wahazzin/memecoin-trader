# Paper bot check-in (2026-12-31 00:16 UTC)

> PAPER ONLY. Fills = live Jupiter quotes (worse of two, 2 s apart) + measured costs (COST_FACTORS.md).

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 1600 / 260 / 21 | 1592 | 22% | +0.2976 | -0.2062 | **-0.0929** | -147.9452 | 11.019 (top-ups 139.42) | -148.953 | 8 | 0 |
| `m1_random` | 1724 / 212 / 129 | 1721 | 23% | +0.3120 | -0.2054 | **-0.0845** | -145.4733 | 11.831 (top-ups 138.12) | -146.450 | 3 | 0 |

- Exit reasons: {'take_profit': 737, 'stop_loss': 2117, 'no_volume_15m': 458, 'max_hold_60m': 1}
- Sells priced by the verified curve formula because Jupiter had no route: 1688
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +3.840, m1_random +8.844
- Circuit breakers fired: 140
- Stream gaps logged: 161394

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.

## Since amendment B2 (2026-11-24 00:00 UTC, exits from the price paid) — the comparison that counts now

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 618 / 88 / 0 | 610 | 22% | +0.3364 | -0.1926 | **-0.0782** | -47.6735 | 11.019 (top-ups 139.42) | -49.776 | 8 | 0 |
| `m1_random` | 726 / 102 / 14 | 724 | 22% | +0.4003 | -0.1947 | **-0.0640** | -46.3535 | 11.831 (top-ups 138.12) | -46.926 | 2 | 0 |

- Exit reasons: {'stop_loss': 828, 'take_profit': 249, 'no_volume_15m': 257}
- Sells priced by the verified curve formula because Jupiter had no route: 849
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +0.954, m1_random +2.217
- Circuit breakers fired: 44
- Stream gaps logged: 57430

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.
