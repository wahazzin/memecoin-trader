# Paper bot check-in (2026-12-24 01:07 UTC)

> PAPER ONLY. Fills = live Jupiter quotes (worse of two, 2 s apart) + measured costs (COST_FACTORS.md).

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 1422 / 234 / 21 | 1422 | 23% | +0.2954 | -0.2072 | **-0.0941** | -133.7775 | 11.670 (top-ups 125.99) | -134.686 | 0 | 0 |
| `m1_random` | 1461 / 173 / 129 | 1455 | 24% | +0.2923 | -0.2092 | **-0.0910** | -132.3343 | 12.420 (top-ups 124.80) | -132.684 | 6 | 0 |

- Exit reasons: {'take_profit': 663, 'stop_loss': 1846, 'no_volume_15m': 367, 'max_hold_60m': 1}
- Sells priced by the verified curve formula because Jupiter had no route: 1396
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +3.641, m1_random +8.339
- Circuit breakers fired: 127
- Stream gaps logged: 134043

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.

## Since amendment B2 (2026-11-24 00:00 UTC, exits from the price paid) — the comparison that counts now

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 440 / 62 / 0 | 440 | 21% | +0.3443 | -0.1904 | **-0.0761** | -33.5058 | 11.670 (top-ups 125.99) | -35.509 | 0 | 0 |
| `m1_random` | 463 / 63 / 14 | 457 | 22% | +0.3883 | -0.2002 | **-0.0727** | -33.2406 | 12.420 (top-ups 124.80) | -33.160 | 6 | 0 |

- Exit reasons: {'stop_loss': 556, 'take_profit': 175, 'no_volume_15m': 166}
- Sells priced by the verified curve formula because Jupiter had no route: 556
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +0.755, m1_random +1.712
- Circuit breakers fired: 31
- Stream gaps logged: 30079

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.
