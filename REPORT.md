# Paper bot check-in (2026-12-01 00:16 UTC)

> PAPER ONLY. Fills = live Jupiter quotes (worse of two, 2 s apart) + measured costs (COST_FACTORS.md).

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 1200 / 200 / 21 | 1193 | 23% | +0.2794 | -0.2107 | **-0.0973** | -116.1305 | 15.042 (top-ups 111.78) | -117.100 | 7 | 0 |
| `m1_random` | 1210 / 139 / 119 | 1208 | 24% | +0.2734 | -0.2083 | **-0.0939** | -113.4107 | 16.630 (top-ups 110.33) | -113.853 | 2 | 0 |

- Exit reasons: {'take_profit': 583, 'stop_loss': 1547, 'no_volume_15m': 270, 'max_hold_60m': 1}
- Sells priced by the verified curve formula because Jupiter had no route: 1076
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +3.386, m1_random +7.299
- Circuit breakers fired: 110
- Stream gaps logged: 125829

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.

## Since amendment B2 (2026-11-24 00:00 UTC, exits from the price paid) — the comparison that counts now

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 218 / 28 / 0 | 211 | 24% | +0.2991 | -0.1914 | **-0.0752** | -15.8588 | 15.042 (top-ups 111.78) | -17.923 | 7 | 0 |
| `m1_random` | 212 / 29 / 4 | 210 | 20% | +0.3874 | -0.1855 | **-0.0682** | -14.3170 | 16.630 (top-ups 110.33) | -14.329 | 2 | 0 |

- Exit reasons: {'stop_loss': 257, 'take_profit': 95, 'no_volume_15m': 69}
- Sells priced by the verified curve formula because Jupiter had no route: 236
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +0.500, m1_random +0.672
- Circuit breakers fired: 14
- Stream gaps logged: 21865

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.
