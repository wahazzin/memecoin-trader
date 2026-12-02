# Paper bot check-in (2026-12-02 00:27 UTC)

> PAPER ONLY. Fills = live Jupiter quotes (worse of two, 2 s apart) + measured costs (COST_FACTORS.md).

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 1236 / 209 / 21 | 1232 | 23% | +0.2849 | -0.2085 | **-0.0936** | -115.2948 | 16.092 (top-ups 111.78) | -118.241 | 4 | 0 |
| `m1_random` | 1242 / 140 / 119 | 1241 | 24% | +0.2827 | -0.2077 | **-0.0908** | -112.6257 | 16.514 (top-ups 110.33) | -116.312 | 1 | 0 |

- Exit reasons: {'take_profit': 596, 'stop_loss': 1584, 'no_volume_15m': 292, 'max_hold_60m': 1}
- Sells priced by the verified curve formula because Jupiter had no route: 1126
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +3.484, m1_random +7.335
- Circuit breakers fired: 112
- Stream gaps logged: 129474

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.

## Since amendment B2 (2026-11-24 00:00 UTC, exits from the price paid) — the comparison that counts now

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 254 / 37 / 0 | 250 | 24% | +0.3216 | -0.1833 | **-0.0601** | -15.0231 | 16.092 (top-ups 111.78) | -19.063 | 4 | 0 |
| `m1_random` | 244 / 30 / 4 | 243 | 21% | +0.4206 | -0.1854 | **-0.0557** | -13.5320 | 16.514 (top-ups 110.33) | -16.788 | 1 | 0 |

- Exit reasons: {'stop_loss': 294, 'take_profit': 108, 'no_volume_15m': 91}
- Sells priced by the verified curve formula because Jupiter had no route: 286
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +0.598, m1_random +0.708
- Circuit breakers fired: 16
- Stream gaps logged: 25510

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.
