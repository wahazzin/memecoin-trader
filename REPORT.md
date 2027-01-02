# Paper bot check-in (2027-01-02 00:00 UTC)

> PAPER ONLY. Fills = live Jupiter quotes (worse of two, 2 s apart) + measured costs (COST_FACTORS.md).

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 1628 / 267 / 21 | 1627 | 22% | +0.2959 | -0.2055 | **-0.0930** | -151.3494 | 8.080 (top-ups 139.42) | -151.703 | 1 | 0 |
| `m1_random` | 1748 / 213 / 129 | 1747 | 23% | +0.3104 | -0.2056 | **-0.0854** | -149.1296 | 8.465 (top-ups 138.12) | -149.816 | 1 | 0 |

- Exit reasons: {'take_profit': 745, 'stop_loss': 2151, 'no_volume_15m': 477, 'max_hold_60m': 1}
- Sells priced by the verified curve formula because Jupiter had no route: 1736
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +3.840, m1_random +8.859
- Circuit breakers fired: 144
- Stream gaps logged: 181216

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.

## Since amendment B2 (2026-11-24 00:00 UTC, exits from the price paid) — the comparison that counts now

| Arm | Buys filled / failed / no route | Closed | Win rate | Avg win | Avg loss | **Expectancy / trade** | Total P&L (SOL) | Equity now (all top-ups so far) | Max drawdown (SOL, top-ups removed) | Open | Stuck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `m1_pass` | 647 / 95 / 0 | 645 | 22% | +0.3299 | -0.1916 | **-0.0792** | -51.0777 | 8.080 (top-ups 139.42) | -52.526 | 2 | 0 |
| `m1_random` | 750 / 103 / 14 | 749 | 22% | +0.3960 | -0.1955 | **-0.0668** | -50.0358 | 8.465 (top-ups 138.12) | -50.292 | 1 | 0 |

- Exit reasons: {'stop_loss': 861, 'take_profit': 257, 'no_volume_15m': 276}
- Sells priced by the verified curve formula because Jupiter had no route: 896
- Delay sensitivity (sells only): SOL gained if sells had filled at the first quote instead of the worse one: m1_pass +0.954, m1_random +2.232
- Circuit breakers fired: 48
- Stream gaps logged: 77253

Equity now includes paper top-ups (BOT_SPEC B1); max drawdown is computed with top-ups removed.
Expectancy = win rate × avg win + loss rate × avg loss, per closed trade, in SOL after all costs (rule 6).
The test is `m1_pass` vs `m1_random` (same entry moment, checks vs no checks). See BOT_SPEC.md.
