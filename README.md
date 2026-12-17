# Divisor Sum Sprint 64

[![make.fun](https://make.fun/badge/u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3.svg)](https://make.fun/bounty/u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3)
[![rank](https://make.fun/badge/u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3/ghalydongdong/divisor-sum-sprint-64/rank.svg)](https://make.fun/bounty/u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3)
[![reward](https://make.fun/badge/u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3/ghalydongdong/divisor-sum-sprint-64/reward.svg)](https://make.fun/bounty/u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3)

Sigma looks harmless until a query carries two large prime factors near the square-root boundary.
This solver therefore strips small factors first, then proves primality with fixed Miller-Rabin witnesses.
Any stubborn composite remainder is split by Brent's batched Pollard rho rather than trial division to exhaustion.
Once the factor multiset is known, each prime power contributes its geometric divisor sum in one exact integer step.
Repeated queries reuse cached factorisations and cached sigma values, so duplicate-heavy batches stay cheap.
The same code path serves stdin for quick checks and `/input/*.in` files for file-based grading.
Queries are accepted across the stated range from 2 through 4611686018427387903.
No third-party package is required; Python's built-in modular exponentiation does the heavy lifting.

Run it with:

```bash
printf '3\n6\n28\n97\n' | python3 main.py
```

Entry fee: $0 (zero fee).

The finish line is not factoring fast once; it is factoring the awkward batch without blinking.
