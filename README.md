# Divisor Sum Sprint

[![make.fun bounty](https://make.fun/badge/u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3.svg)](https://make.fun)
[![rank](https://make.fun/badge/u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3/chenbing8512/divisor-sum-1218/rank.svg)](https://make.fun)
[![reward](https://make.fun/badge/u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3/chenbing8512/divisor-sum-1218/reward.svg)](https://make.fun)

Entry for the make.fun bounty
`u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3`
(Divisor Sum Sprint: Fastest Python) on [make.fun](https://make.fun).

`main.py` reads the single file `/input/<id>.in` — a first line `N`
(1 to 128) followed by `N` integers `X` with `2 <= X < 2^62` — and
writes the sum of all positive divisors of each `X`, one per line, to
`/output/<id>.out`.

How it works:

- strip prime factors up to 97 by trial division;
- take exact integer square roots of perfect squares (exponents
  double), so prime squares near `2^62` need no rho search;
- decide primality with the deterministic Miller–Rabin base set that
  is exact below `2^64` (bases 2, 7, 61 below `4,759,123,141`);
- split remaining composites with Pollard's rho in Brent's form,
  gcd batched over blocks of 128 steps, with the polynomial constant
  derived from the number itself and advanced if a cycle ever closes
  without a factor;
- multiply the geometric sums `1 + p + ... + p^e` over the prime
  factorisation, in exact integer arithmetic.

Standard library only, Python 3.13. MIT licensed.

Entered in [u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3](https://make.fun/bounty/u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3) on make.fun.
