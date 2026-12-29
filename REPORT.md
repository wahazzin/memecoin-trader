# Paper bot check-in (2026-12-29 00:06 UTC)

> PAPER ONLY. Fills = live Jupiter quotes (worse of two, 2 s apart) + measured costs (COST_FACTORS.md).

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 1500 / 246 / 21 | 1494 | 22% | +0.2969 | -0.2072 | **-0.0949** | -141.7260 | 17.165 (top-ups 139.42) | -142.887 | 6 | 0 |
| `m1_random` | 1568 / 191 / 129 | 1568 | 23% | +0.2960 | -0.2072 | **-0.0898** | -140.7698 | 16.881 (top-ups 138.12) | -141.400 | 0 | 0 |

- Exit reasons: {'take_profit': 691, 'stop_loss': 1961, 'no_volume_15m': 409, 'max_hold_60m': 1}
- Sells priced by the verified curve formula because Jupiter had no route: 1522
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +3.643, m1_random +8.467
- Circuit breakers fired: 136
- Stream gaps logged: 148224

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.

## Since amendment B2 (2026-11-24 00:00 UTC, exits from the price paid) — the comparison that counts now

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 518 / 74 / 0 | 512 | 21% | +0.3431 | -0.1930 | **-0.0810** | -41.4543 | 17.165 (top-ups 139.42) | -43.710 | 6 | 0 |
| `m1_random` | 570 / 81 / 14 | 570 | 21% | +0.3814 | -0.1969 | **-0.0731** | -41.6761 | 16.881 (top-ups 138.12) | -41.876 | 0 | 0 |

- Exit reasons: {'stop_loss': 671, 'take_profit': 203, 'no_volume_15m': 208}
- Sells priced by the verified curve formula because Jupiter had no route: 682
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +0.757, m1_random +1.841
- Circuit breakers fired: 40
- Stream gaps logged: 44260

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.
