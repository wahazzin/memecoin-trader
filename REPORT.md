# Paper bot check-in (2026-11-29 01:15 UTC)

> PAPER ONLY. Fills = live Jupiter quotes (worse of two, 2 s apart) + measured costs (COST_FACTORS.md).

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 1152 / 193 / 21 | 1152 | 23% | +0.2826 | -0.2116 | **-0.0966** | -111.3334 | 5.770 (top-ups 97.55) | -112.142 | 0 | 0 |
| `m1_random` | 1120 / 126 / 118 | 1120 | 24% | +0.2576 | -0.2102 | **-0.0979** | -109.5988 | 6.392 (top-ups 96.30) | -110.454 | 0 | 0 |

- Exit reasons: {'take_profit': 557, 'stop_loss': 1464, 'no_volume_15m': 250, 'max_hold_60m': 1}
- Sells priced by the verified curve formula because Jupiter had no route: 1003
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +3.344, m1_random +7.124
- Circuit breakers fired: 107
- Stream gaps logged: 120509

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.

## Since amendment B2 (2026-11-24 00:00 UTC, exits from the price paid) — the comparison that counts now

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 170 / 21 / 0 | 170 | 25% | +0.3235 | -0.1926 | **-0.0651** | -11.0617 | 5.770 (top-ups 97.55) | -12.965 | 0 | 0 |
| `m1_random` | 122 / 16 / 3 | 122 | 20% | +0.2996 | -0.1855 | **-0.0861** | -10.5051 | 6.392 (top-ups 96.30) | -10.930 | 0 | 0 |

- Exit reasons: {'stop_loss': 174, 'take_profit': 69, 'no_volume_15m': 49}
- Sells priced by the verified curve formula because Jupiter had no route: 163
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +0.458, m1_random +0.498
- Circuit breakers fired: 11
- Stream gaps logged: 16545

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.
