# Paper bot check-in (2026-12-28 01:48 UTC)

> PAPER ONLY. Fills = live Jupiter quotes (worse of two, 2 s apart) + measured costs (COST_FACTORS.md).

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 1477 / 243 / 21 | 1477 | 22% | +0.2913 | -0.2067 | **-0.0961** | -141.9495 | 16.898 (top-ups 139.42) | -142.887 | 0 | 0 |
| `m1_random` | 1561 / 189 / 129 | 1560 | 23% | +0.2960 | -0.2073 | **-0.0895** | -139.6940 | 18.575 (top-ups 138.12) | -141.176 | 1 | 0 |

- Exit reasons: {'take_profit': 687, 'stop_loss': 1943, 'no_volume_15m': 406, 'max_hold_60m': 1}
- Sells priced by the verified curve formula because Jupiter had no route: 1501
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +3.643, m1_random +8.464
- Circuit breakers fired: 135
- Stream gaps logged: 144282

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.

## Since amendment B2 (2026-11-24 00:00 UTC, exits from the price paid) — the comparison that counts now

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 495 / 71 / 0 | 495 | 21% | +0.3274 | -0.1910 | **-0.0842** | -41.6778 | 16.898 (top-ups 139.42) | -43.710 | 0 | 0 |
| `m1_random` | 563 / 79 / 14 | 562 | 22% | +0.3823 | -0.1970 | **-0.0722** | -40.6003 | 17.938 (top-ups 138.12) | -41.652 | 1 | 0 |

- Exit reasons: {'stop_loss': 653, 'take_profit': 199, 'no_volume_15m': 205}
- Sells priced by the verified curve formula because Jupiter had no route: 661
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +0.757, m1_random +1.838
- Circuit breakers fired: 39
- Stream gaps logged: 40319

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.
