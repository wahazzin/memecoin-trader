# Paper bot check-in (2026-12-31 00:32 UTC)

> PAPER ONLY. Fills = live Jupiter quotes (worse of two, 2 s apart) + measured costs (COST_FACTORS.md).

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 1614 / 265 / 21 | 1610 | 23% | +0.2962 | -0.2059 | **-0.0927** | -149.1876 | 9.914 (top-ups 139.42) | -149.867 | 4 | 0 |
| `m1_random` | 1729 / 212 / 129 | 1728 | 23% | +0.3105 | -0.2054 | **-0.0845** | -145.9543 | 12.399 (top-ups 138.12) | -146.450 | 1 | 0 |

- Exit reasons: {'take_profit': 741, 'stop_loss': 2128, 'no_volume_15m': 468, 'max_hold_60m': 1}
- Sells priced by the verified curve formula because Jupiter had no route: 1711
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +3.840, m1_random +8.846
- Circuit breakers fired: 141
- Stream gaps logged: 161540

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.

## Since amendment B2 (2026-11-24 00:00 UTC, exits from the price paid) — the comparison that counts now

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 632 / 93 / 0 | 628 | 22% | +0.3311 | -0.1920 | **-0.0779** | -48.9160 | 9.914 (top-ups 139.42) | -50.690 | 4 | 0 |
| `m1_random` | 731 / 102 / 14 | 730 | 22% | +0.3972 | -0.1947 | **-0.0642** | -46.8606 | 12.399 (top-ups 138.12) | -46.926 | 1 | 0 |

- Exit reasons: {'stop_loss': 838, 'take_profit': 253, 'no_volume_15m': 267}
- Sells priced by the verified curve formula because Jupiter had no route: 871
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +0.954, m1_random +2.219
- Circuit breakers fired: 45
- Stream gaps logged: 57576

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.
