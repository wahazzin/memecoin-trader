# Paper bot check-in (2026-12-02 00:17 UTC)

> PAPER ONLY. Fills = live Jupiter quotes (worse of two, 2 s apart) + measured costs (COST_FACTORS.md).

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 1228 / 208 / 21 | 1219 | 23% | +0.2817 | -0.2089 | **-0.0950** | -115.7968 | 15.365 (top-ups 111.78) | -118.241 | 9 | 0 |
| `m1_random` | 1237 / 140 / 119 | 1234 | 24% | +0.2798 | -0.2078 | **-0.0920** | -113.5178 | 16.511 (top-ups 110.33) | -116.312 | 3 | 0 |

- Exit reasons: {'take_profit': 592, 'stop_loss': 1575, 'no_volume_15m': 285, 'max_hold_60m': 1}
- Sells priced by the verified curve formula because Jupiter had no route: 1114
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +3.470, m1_random +7.335
- Circuit breakers fired: 112
- Stream gaps logged: 129422

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.

## Since amendment B2 (2026-11-24 00:00 UTC, exits from the price paid) — the comparison that counts now

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 246 / 36 / 0 | 237 | 24% | +0.3080 | -0.1838 | **-0.0655** | -15.5251 | 15.365 (top-ups 111.78) | -19.063 | 9 | 0 |
| `m1_random` | 239 / 30 / 4 | 236 | 21% | +0.4120 | -0.1851 | **-0.0611** | -14.4241 | 16.511 (top-ups 110.33) | -16.788 | 3 | 0 |

- Exit reasons: {'stop_loss': 285, 'take_profit': 104, 'no_volume_15m': 84}
- Sells priced by the verified curve formula because Jupiter had no route: 274
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +0.584, m1_random +0.708
- Circuit breakers fired: 16
- Stream gaps logged: 25458

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.
