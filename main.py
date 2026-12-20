# Divisor-sum solver: Pollard Rho factorisation, then multiplicative sigma.
import sys
import os
import glob
from math import gcd
from random import Random

SMALL_PRIMES = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37]
# Deterministic Miller-Rabin bases for n < 2^64.
MR_BASES = [2, 325, 9375, 28178, 450775, 9780504, 1795265022]
rng = Random(20261220)


def is_prime(n):
    if n < 2:
        return False
    for p in SMALL_PRIMES:
        if n % p == 0:
            return n == p
    d = n - 1
    r = 0
    while d % 2 == 0:
        d //= 2
        r += 1
    for a in MR_BASES:
        if a % n == 0:
            continue
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(r - 1):
            x = (x * x) % n
            if x == n - 1:
                break
        else:
            return False
    return True


def pollard_rho(n):
    if n % 2 == 0:
        return 2
    if n % 3 == 0:
        return 3
    while True:
        y = rng.randrange(1, n)
        c = rng.randrange(1, n)
        m = 128
        g = 1
        r = 1
        q = 1
        x = ys = 0
        # Brent's cycle search with batched gcd: gcd calls stay rare.
        while g == 1:
            x = y
            for _ in range(r):
                y = (y * y + c) % n
            k = 0
            while k < r and g == 1:
                ys = y
                for _ in range(min(m, r - k)):
                    y = (y * y + c) % n
                    q = q * abs(x - y) % n
                g = gcd(q, n)
                k += m
            r <<= 1
        if g == n:
            g = 1
            while g == 1:
                ys = (ys * ys + c) % n
                g = gcd(abs(x - ys), n)
        if g != n:
            return g


def factor_into(n, out):
    if n == 1:
        return
    if is_prime(n):
        out[n] = out.get(n, 0) + 1
        return
    d = pollard_rho(n)
    factor_into(d, out)
    factor_into(n // d, out)


def sigma(n):
    if n == 1:
        return 1
    factors = {}
    # Strip small primes first; most inputs shed factors cheaply here.
    for p in SMALL_PRIMES:
        while n % p == 0:
            factors[p] = factors.get(p, 0) + 1
            n //= p
    if n > 1:
        factor_into(n, factors)
    total = 1
    for p, e in factors.items():
        total *= (pow(p, e + 1) - 1) // (p - 1)
    return total


def solve_text(text):
    nums = [int(t) for t in text.split()]
    if not nums:
        return ""
    # First integer is the count; ignore any trailing values beyond it.
    count = max(0, nums[0])
    values = nums[1:1 + count]
    return "\n".join(str(sigma(v)) for v in values) + "\n"


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    files = sorted(glob.glob(os.path.join(in_dir, "*.in"))) if os.path.isdir(in_dir) else []
    if files:
        os.makedirs(out_dir, exist_ok=True)
        for path in files:
            with open(path, "r", encoding="utf-8") as fh:
                result = solve_text(fh.read())
            name = os.path.splitext(os.path.basename(path))[0] + ".out"
            with open(os.path.join(out_dir, name), "w", encoding="utf-8") as fh:
                fh.write(result)
        return
    sys.stdout.write(solve_text(sys.stdin.read()))


if __name__ == "__main__":
    main()
