# Divisor Sum 128

Entry for [128 Big Numbers Divisor Sum: Fastest Python](https://make.fun/c/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063) on make.fun.

`main.py` (Python 3.13, standard library only) reads N (1-128) then N
integers X (2 to 2^62-1) from `/input/<id>.in` (`MAKEFUN_INPUT_DIR`
overrides; stdin if no `.in` file) and writes sigma(X), the sum of all
positive divisors of X, one per line to `/output/<id>.out`
(`MAKEFUN_OUTPUT_DIR` overrides).

Method: trial division by primes below 1000; exact square check, so
prime squares need no search; deterministic Miller-Rabin for n < 2^64
(seven bases: strong pseudoprimes and Carmichael numbers are judged
composite); Pollard-Brent rho with batched gcd and restart constants;
sigma from prime exponents, exact integers; repeats factored once.

Local (Python 3.12, shared CPU): four public examples byte-identical
to the reference, worst wall about 81 ms including start vs the
750 ms cap; synthetic batch of 5 semiprimes of two ~2^31 primes plus
11 medium ones among 128 numbers about 240 ms in-process.

MIT licensed.
