# Divisor Sum Sprint

[![make.fun](https://make.fun/badge/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063.svg)](https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063)

Reads N then N integers up to 2^62 and prints each divisor sum.
Small primes are stripped first for the cheap factors.
Deterministic Miller-Rabin settles primality below 2^64.
Brent-style Pollard Rho splits the hard composite remainder.
Sigma then follows from the prime exponents, multiplicatively.
Input comes from /input files when present, else stdin.
Output mirrors that choice, one answer per line.

## Running it

```sh
python3 main.py < input.txt
```

## Licence

Released under the MIT licence; see the LICENSE file.
