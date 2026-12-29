# Paper bot check-in (2026-12-29 02:47 UTC)

> PAPER ONLY. Fills = live Jupiter quotes (worse of two, 2 s apart) + measured costs (COST_FACTORS.md).

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 1543 / 253 / 21 | 1543 | 22% | +0.2968 | -0.2070 | **-0.0940** | -145.0885 | 13.740 (top-ups 139.42) | -146.046 | 0 | 0 |
| `m1_random` | 1639 / 197 / 129 | 1637 | 23% | +0.3066 | -0.2057 | **-0.0871** | -142.6257 | 15.143 (top-ups 138.12) | -143.373 | 2 | 0 |

- Exit reasons: {'take_profit': 709, 'stop_loss': 2031, 'no_volume_15m': 439, 'max_hold_60m': 1}
- Sells priced by the verified curve formula because Jupiter had no route: 1601
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +3.665, m1_random +8.661
- Circuit breakers fired: 137
- Stream gaps logged: 148554

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.

## Since amendment B2 (2026-11-24 00:00 UTC, exits from the price paid) — the comparison that counts now

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 561 / 81 / 0 | 561 | 21% | +0.3377 | -0.1935 | **-0.0799** | -44.8168 | 13.740 (top-ups 139.42) | -46.868 | 0 | 0 |
| `m1_random` | 641 / 87 / 14 | 639 | 21% | +0.4030 | -0.1943 | **-0.0681** | -43.5320 | 15.143 (top-ups 138.12) | -43.849 | 2 | 0 |

- Exit reasons: {'stop_loss': 741, 'take_profit': 221, 'no_volume_15m': 238}
- Sells priced by the verified curve formula because Jupiter had no route: 761
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +0.779, m1_random +2.034
- Circuit breakers fired: 41
- Stream gaps logged: 44590

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.
