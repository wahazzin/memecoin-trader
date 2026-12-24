# Paper bot check-in (2026-12-24 18:45 UTC)

> PAPER ONLY. Fills = live Jupiter quotes (worse of two, 2 s apart) + measured costs (COST_FACTORS.md).

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 1422 / 234 / 21 | 1422 | 23% | +0.2954 | -0.2072 | **-0.0941** | -133.7775 | 11.670 (top-ups 125.99) | -134.686 | 0 | 0 |
| `m1_random` | 1469 / 174 / 129 | 1469 | 24% | +0.2919 | -0.2089 | **-0.0903** | -132.6331 | 11.740 (top-ups 124.80) | -133.218 | 0 | 0 |

- Exit reasons: {'take_profit': 665, 'stop_loss': 1853, 'no_volume_15m': 372, 'max_hold_60m': 1}
- Sells priced by the verified curve formula because Jupiter had no route: 1403
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +3.641, m1_random +8.341
- Circuit breakers fired: 128
- Stream gaps logged: 134291

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.

## Since amendment B2 (2026-11-24 00:00 UTC, exits from the price paid) — the comparison that counts now

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 440 / 62 / 0 | 440 | 21% | +0.3443 | -0.1904 | **-0.0761** | -33.5058 | 11.670 (top-ups 125.99) | -35.509 | 0 | 0 |
| `m1_random` | 471 / 64 / 14 | 471 | 22% | +0.3827 | -0.1998 | **-0.0712** | -33.5393 | 11.740 (top-ups 124.80) | -33.694 | 0 | 0 |

- Exit reasons: {'stop_loss': 563, 'take_profit': 177, 'no_volume_15m': 171}
- Sells priced by the verified curve formula because Jupiter had no route: 563
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +0.755, m1_random +1.715
- Circuit breakers fired: 32
- Stream gaps logged: 30327

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.
