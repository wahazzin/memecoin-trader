# Paper bot check-in (2026-12-24 01:02 UTC)

> PAPER ONLY. Fills = live Jupiter quotes (worse of two, 2 s apart) + measured costs (COST_FACTORS.md).

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 1422 / 234 / 21 | 1422 | 23% | +0.2954 | -0.2072 | **-0.0941** | -133.7775 | 11.670 (top-ups 125.99) | -134.686 | 0 | 0 |
| `m1_random` | 1456 / 170 / 129 | 1450 | 24% | +0.2918 | -0.2093 | **-0.0911** | -132.1470 | 12.480 (top-ups 124.80) | -132.684 | 6 | 0 |

- Exit reasons: {'take_profit': 662, 'stop_loss': 1843, 'no_volume_15m': 366, 'max_hold_60m': 1}
- Sells priced by the verified curve formula because Jupiter had no route: 1391
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +3.641, m1_random +8.339
- Circuit breakers fired: 127
- Stream gaps logged: 134041

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.

## Since amendment B2 (2026-11-24 00:00 UTC, exits from the price paid) — the comparison that counts now

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 440 / 62 / 0 | 440 | 21% | +0.3443 | -0.1904 | **-0.0761** | -33.5058 | 11.670 (top-ups 125.99) | -35.509 | 0 | 0 |
| `m1_random` | 458 / 60 / 14 | 452 | 22% | +0.3877 | -0.2007 | **-0.0731** | -33.0533 | 12.480 (top-ups 124.80) | -33.160 | 6 | 0 |

- Exit reasons: {'stop_loss': 553, 'take_profit': 174, 'no_volume_15m': 165}
- Sells priced by the verified curve formula because Jupiter had no route: 551
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +0.755, m1_random +1.712
- Circuit breakers fired: 31
- Stream gaps logged: 30077

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.
