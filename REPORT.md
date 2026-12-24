# Paper bot check-in (2026-12-24 01:12 UTC)

> PAPER ONLY. Fills = live Jupiter quotes (worse of two, 2 s apart) + measured costs (COST_FACTORS.md).

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 1422 / 234 / 21 | 1422 | 23% | +0.2954 | -0.2072 | **-0.0941** | -133.7775 | 11.670 (top-ups 125.99) | -134.686 | 0 | 0 |
| `m1_random` | 1465 / 173 / 129 | 1460 | 24% | +0.2927 | -0.2092 | **-0.0906** | -132.3267 | 12.837 (top-ups 124.80) | -132.684 | 5 | 0 |

- Exit reasons: {'take_profit': 664, 'stop_loss': 1849, 'no_volume_15m': 368, 'max_hold_60m': 1}
- Sells priced by the verified curve formula because Jupiter had no route: 1398
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +3.641, m1_random +8.341
- Circuit breakers fired: 127
- Stream gaps logged: 134043

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.

## Since amendment B2 (2026-11-24 00:00 UTC, exits from the price paid) — the comparison that counts now

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 440 / 62 / 0 | 440 | 21% | +0.3443 | -0.1904 | **-0.0761** | -33.5058 | 11.670 (top-ups 125.99) | -35.509 | 0 | 0 |
| `m1_random` | 467 / 63 / 14 | 462 | 22% | +0.3879 | -0.2006 | **-0.0719** | -33.2330 | 12.837 (top-ups 124.80) | -33.160 | 5 | 0 |

- Exit reasons: {'stop_loss': 559, 'take_profit': 176, 'no_volume_15m': 167}
- Sells priced by the verified curve formula because Jupiter had no route: 558
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +0.755, m1_random +1.715
- Circuit breakers fired: 31
- Stream gaps logged: 30079

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.
