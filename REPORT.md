# Paper bot check-in (2026-12-30 01:47 UTC)

> PAPER ONLY. Fills = live Jupiter quotes (worse of two, 2 s apart) + measured costs (COST_FACTORS.md).

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 1575 / 257 / 21 | 1575 | 22% | +0.2972 | -0.2062 | **-0.0937** | -147.5823 | 11.237 (top-ups 139.42) | -148.555 | 0 | 0 |
| `m1_random` | 1712 / 212 / 129 | 1710 | 23% | +0.3127 | -0.2058 | **-0.0848** | -145.0250 | 12.814 (top-ups 138.12) | -145.466 | 2 | 0 |

- Exit reasons: {'take_profit': 725, 'stop_loss': 2104, 'no_volume_15m': 455, 'max_hold_60m': 1}
- Sells priced by the verified curve formula because Jupiter had no route: 1672
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +3.714, m1_random +8.831
- Circuit breakers fired: 139
- Stream gaps logged: 153860

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.

## Since amendment B2 (2026-11-24 00:00 UTC, exits from the price paid) — the comparison that counts now

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 593 / 85 / 0 | 593 | 21% | +0.3371 | -0.1923 | **-0.0798** | -47.3106 | 11.237 (top-ups 139.42) | -49.377 | 0 | 0 |
| `m1_random` | 714 / 102 / 14 | 712 | 22% | +0.4064 | -0.1955 | **-0.0645** | -45.9312 | 12.814 (top-ups 138.12) | -45.942 | 2 | 0 |

- Exit reasons: {'stop_loss': 814, 'take_profit': 237, 'no_volume_15m': 254}
- Sells priced by the verified curve formula because Jupiter had no route: 832
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +0.828, m1_random +2.205
- Circuit breakers fired: 43
- Stream gaps logged: 49896

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.
