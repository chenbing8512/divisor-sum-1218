"""Sum of divisors sigma(X) for up to 128 integers X < 2^62.

Reads the single file /input/<id>.in (first line N, then N lines each
holding one X) and writes one sigma(X) per line to /output/<id>.out.
Falls back to stdin/stdout when /input holds no file (local testing).

Method: strip prime factors up to 97, take exact square roots of
perfect squares, decide primality with the deterministic Miller-Rabin
base set that is exact below 2^64, split remaining composites with
Pollard's rho in Brent's form (batched gcd), then multiply the
geometric sums (1 + p + ... + p^e) over the prime factorisation.
All arithmetic is exact Python integers.
"""

import os
from math import gcd, isqrt

SMALL_PRIMES = (
    2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47,
    53, 59, 61, 67, 71, 73, 79, 83, 89, 97,
)

# Deterministic for every n < 2^64 (well-known seven-base set).
MR_BASES = (2, 325, 9375, 28178, 450775, 9780504, 1795265022)


def is_prime(n):
    """Exact primality for odd n with no prime factor <= 97, n < 2^64."""
    d = n - 1
    s = (d & -d).bit_length() - 1
    d >>= s
    nm1 = n - 1
    # Bases 2, 7, 61 already decide every n below this bound.
    bases = (2, 7, 61) if n < 4759123141 else MR_BASES
    for a in bases:
        a %= n
        if a == 0:
            continue
        x = pow(a, d, n)
        if x == 1 or x == nm1:
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == nm1:
                break
        else:
            return False
    return True


def pollard_brent(n):
    """Return a nontrivial factor of composite n (no factor <= 97).

    Brent's cycle search with the gcd batched over blocks of 128
    steps.  The polynomial constant and start are derived from n so
    runs are deterministic; if a polynomial closes its cycle without
    splitting n, the next constant is tried.
    """
    c = 1 + ((n >> 24) % 997)
    while True:
        y = 2 + (n % 251)
        r = 1
        g = 1
        ys = y
        x = y
        while g == 1 and r <= 1 << 21:
            x = y
            for _ in range(r):
                y = (y * y + c) % n
            k = 0
            while k < r and g == 1:
                ys = y
                block = r - k
                if block > 128:
                    block = 128
                q = 1
                for _ in range(block):
                    y = (y * y + c) % n
                    q = q * (x - y) % n
                g = gcd(q, n)
                k += block
            r <<= 1
        if g == n:
            # The block caught both factors at once (or the cycle
            # closed); walk it again one step at a time.
            g = 1
            while g == 1:
                ys = (ys * ys + c) % n
                g = gcd(x - ys, n)
        if 1 < g < n:
            return g
        c += 1


def factor_into(n, out):
    """Add the prime factorisation of n >= 2 into dict out."""
    for p in SMALL_PRIMES:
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
    # n now has no prime factor <= 97 (or is itself prime).  Every
    # divisor split off below inherits that, so no re-stripping.
    stack = [(n, 1)]
    while stack:
        m, mult = stack.pop()
        if m == 1:
            continue
        root = isqrt(m)
        if root * root == m:
            stack.append((root, mult * 2))
            continue
        if is_prime(m):
            out[m] = out.get(m, 0) + mult
            continue
        d = pollard_brent(m)
        stack.append((d, mult))
        stack.append((m // d, mult))


def sigma(n):
    factors = {}
    factor_into(n, factors)
    total = 1
    for p, e in factors.items():
        term = 1 + p
        power = p
        for _ in range(e - 1):
            power *= p
            term += power
        total *= term
    return total


def solve(data):
    nums = list(map(int, data.split()))
    if not nums:
        return b""
    xs = nums[1:1 + nums[0]]
    cache = {}
    lines = []
    for x in xs:
        ans = cache.get(x)
        if ans is None:
            ans = sigma(x)
            cache[x] = ans
        lines.append(str(ans))
    return ("\n".join(lines) + "\n").encode()


def main():
    try:
        names = os.listdir("/input")
    except OSError:
        names = []
    if names:
        name = names[0]
        ident = name[:-3] if name.endswith(".in") else name
        with open("/input/" + name, "rb") as fh:
            data = fh.read()
        with open("/output/" + ident + ".out", "wb") as fh:
            fh.write(solve(data))
    else:
        import sys
        sys.stdout.buffer.write(solve(sys.stdin.buffer.read()))


if __name__ == "__main__":
    main()
