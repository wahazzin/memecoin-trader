# Paper bot check-in (2026-12-26 00:18 UTC)

> PAPER ONLY. Fills = live Jupiter quotes (worse of two, 2 s apart) + measured costs (COST_FACTORS.md).

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 1449 / 238 / 21 | 1448 | 22% | +0.2953 | -0.2066 | **-0.0950** | -137.5819 | 7.825 (top-ups 125.99) | -138.574 | 1 | 0 |
| `m1_random` | 1503 / 182 / 129 | 1500 | 24% | +0.2919 | -0.2084 | **-0.0904** | -135.5265 | 8.906 (top-ups 124.80) | -136.415 | 3 | 0 |

- Exit reasons: {'take_profit': 675, 'stop_loss': 1886, 'no_volume_15m': 386, 'max_hold_60m': 1}
- Sells priced by the verified curve formula because Jupiter had no route: 1445
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +3.643, m1_random +8.416
- Circuit breakers fired: 131
- Stream gaps logged: 136944

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.

## Since amendment B2 (2026-11-24 00:00 UTC, exits from the price paid) — the comparison that counts now

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 467 / 66 / 0 | 466 | 21% | +0.3430 | -0.1898 | **-0.0801** | -37.3102 | 7.825 (top-ups 125.99) | -39.396 | 1 | 0 |
| `m1_random` | 505 / 72 / 14 | 502 | 22% | +0.3775 | -0.1989 | **-0.0726** | -36.4328 | 8.906 (top-ups 124.80) | -36.890 | 3 | 0 |

- Exit reasons: {'stop_loss': 596, 'take_profit': 187, 'no_volume_15m': 185}
- Sells priced by the verified curve formula because Jupiter had no route: 605
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +0.757, m1_random +1.790
- Circuit breakers fired: 35
- Stream gaps logged: 32980

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.
