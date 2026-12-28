# Paper bot check-in (2026-12-28 05:32 UTC)

> PAPER ONLY. Fills = live Jupiter quotes (worse of two, 2 s apart) + measured costs (COST_FACTORS.md).

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 1477 / 243 / 21 | 1477 | 22% | +0.2913 | -0.2067 | **-0.0961** | -141.9495 | 16.898 (top-ups 139.42) | -142.887 | 0 | 0 |
| `m1_random` | 1568 / 190 / 129 | 1568 | 23% | +0.2960 | -0.2072 | **-0.0898** | -140.7698 | 16.882 (top-ups 138.12) | -141.399 | 0 | 0 |

- Exit reasons: {'take_profit': 688, 'stop_loss': 1947, 'no_volume_15m': 409, 'max_hold_60m': 1}
- Sells priced by the verified curve formula because Jupiter had no route: 1508
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +3.643, m1_random +8.467
- Circuit breakers fired: 136
- Stream gaps logged: 144564

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.

## Since amendment B2 (2026-11-24 00:00 UTC, exits from the price paid) — the comparison that counts now

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 495 / 71 / 0 | 495 | 21% | +0.3274 | -0.1910 | **-0.0842** | -41.6778 | 16.898 (top-ups 139.42) | -43.710 | 0 | 0 |
| `m1_random` | 570 / 80 / 14 | 570 | 21% | +0.3814 | -0.1969 | **-0.0731** | -41.6761 | 16.882 (top-ups 138.12) | -41.875 | 0 | 0 |

- Exit reasons: {'stop_loss': 657, 'take_profit': 200, 'no_volume_15m': 208}
- Sells priced by the verified curve formula because Jupiter had no route: 668
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +0.757, m1_random +1.841
- Circuit breakers fired: 40
- Stream gaps logged: 40600

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.
