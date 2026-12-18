import os
import sys
from math import gcd, isqrt

SMALL = [i for i in range(2, 1000)
         if all(i % p for p in range(2, isqrt(i) + 1))]


def is_prime(n):
    # Deterministic Miller-Rabin for n < 2^64: seven known bases.
    d = n - 1
    s = (d & -d).bit_length() - 1
    d >>= s
    for a in (2, 325, 9375, 28178, 450775, 9780504, 1795265022):
        a %= n
        if not a:
            continue
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def rho(n):
    # One nontrivial factor of composite n: Pollard-Brent, restarting
    # with the next constant if a cycle closes without splitting n.
    c = 1
    while True:
        y, r, q, g = 2, 1, 1, 1
        while g == 1:
            x = y
            for _ in range(r):
                y = (y * y + c) % n
            k = 0
            while k < r and g == 1:
                ys = y
                for _ in range(min(128, r - k)):
                    y = (y * y + c) % n
                    q = q * (x - y) % n
                g = gcd(q, n)
                k += 128
            r <<= 1
        if g == n:
            g = 1
            while g == 1:
                ys = (ys * ys + c) % n
                g = gcd(x - ys, n)
        if g != n:
            return g
        c += 1


def factor(n, out):
    # Add prime factorisation of n into out (prime -> exponent).
    for p in SMALL:
        if p * p > n:
            break
        if n % p == 0:
            e = 0
            while n % p == 0:
                n //= p
                e += 1
            out[p] = out.get(p, 0) + e
            if n == 1:
                return
    if n == 1:
        return
    r = isqrt(n)  # perfect squares (prime squares too) need no search
    if r * r == n:
        sub = {}
        factor(r, sub)
        for p, e in sub.items():
            out[p] = out.get(p, 0) + 2 * e
    elif is_prime(n):
        out[n] = out.get(n, 0) + 1
    else:
        d = rho(n)
        factor(d, out)
        factor(n // d, out)


def sigma(n, cache):
    if n not in cache:
        fac = {}
        factor(n, fac)
        total = 1
        for p, e in fac.items():
            total *= (p ** (e + 1) - 1) // (p - 1)
        cache[n] = total
    return cache[n]


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    names = ([f for f in os.listdir(in_dir) if f.endswith(".in")]
             if os.path.isdir(in_dir) else [])
    if names:
        name = sorted(names)[0]
        with open(os.path.join(in_dir, name), "rb") as fh:
            data = fh.read()
    else:
        name, data = None, sys.stdin.buffer.read()
    nums = list(map(int, data.split()))
    cache = {}
    text = "".join(f"{sigma(x, cache)}\n" for x in nums[1:1 + nums[0]])
    if name is None:
        sys.stdout.write(text)
    else:
        out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, name[:-3] + ".out"), "w") as fh:
            fh.write(text)


if __name__ == "__main__":
    main()
