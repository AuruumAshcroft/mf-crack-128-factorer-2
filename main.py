import os
from math import gcd, isqrt

# Primes up to 1000 and their primorials in chunks. One gcd against a chunk
# primorial strips every small factor in that chunk at C speed; the chunk is
# only walked prime by prime when the gcd says a factor is present.
_SMALL = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59,
          61, 67, 71, 73, 79, 83, 89, 97, 101, 103, 107, 109, 113, 127, 131,
          137, 139, 149, 151, 157, 163, 167, 173, 179, 181, 191, 193, 197,
          199, 211, 223, 227, 229, 233, 239, 241, 251, 257, 263, 269, 271,
          277, 281, 283, 293, 307, 311, 313, 317, 331, 337, 347, 349, 353,
          359, 367, 373, 379, 383, 389, 397, 401, 409, 419, 421, 431,
          433, 439, 443, 449, 457, 461, 463, 467, 479, 487, 491, 499, 503,
          509, 521, 523, 541, 547, 557, 563, 569, 571, 577, 587, 593, 599,
          601, 607, 613, 617, 619, 631, 641, 643, 647, 653, 659, 661, 673,
          677, 683, 691, 701, 709, 719, 727, 733, 739, 743, 751, 757, 761,
          769, 773, 787, 797, 809, 811, 821, 823, 827, 829, 839, 853, 857,
          859, 863, 877, 881, 883, 887, 907, 911, 919, 929, 937, 941, 947,
          953, 967, 971, 977, 983, 991, 997)
_CHUNKS = []
for _i in range(0, len(_SMALL), 84):
    _part = _SMALL[_i:_i + 84]
    _prod = 1
    for _p in _part:
        _prod *= _p
    _CHUNKS.append((_prod, _part))

# Deterministic Miller-Rabin bases for every n < 2^64.
_BASES = (2, 325, 9375, 28178, 450775, 9780504, 1795265022)


def _is_prime(n):
    # Smaller deterministic base sets suffice below these bounds, saving
    # several modular exponentiations on the many small factors _split sees.
    if n < 1373653:
        bases = (2, 3)
    elif n < 4759123141:
        bases = (2, 7, 61)
    else:
        bases = _BASES
    d = n - 1
    s = (d & -d).bit_length() - 1
    d >>= s
    for a in bases:
        a %= n
        if a == 0:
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


def _brent(n):
    """One nontrivial factor of composite n via Pollard-Brent, batched gcd."""
    if n % 2 == 0:
        return 2
    c = 1
    while True:
        y = (n % 977) + 2
        m = 128
        g = 1
        r = 1
        q = 1
        ys = y
        x = y
        while g == 1:
            x = y
            for _ in range(r):
                y = (y * y + c) % n
            k = 0
            while k < r and g == 1:
                ys = y
                lim = r - k
                if lim > m:
                    lim = m
                for _ in range(lim):
                    y = (y * y + c) % n
                    q = q * (x - y) % n
                g = gcd(q, n)
                k += m
            r <<= 1
        if g == n:
            g = 1
            while g == 1:
                ys = (ys * ys + c) % n
                g = gcd(x - ys, n)
        if g != n:
            return g
        c += 1


def _split(n, out):
    """Append prime factors of n (no factor <= 997) to out, unsorted."""
    if n == 1:
        return
    if _is_prime(n):
        out.append(n)
        return
    r = isqrt(n)
    if r * r == n:
        _split(r, out)
        _split(r, out)
        return
    d = _brent(n)
    _split(d, out)
    _split(n // d, out)


def factor_line(n):
    out = []
    for prod, part in _CHUNKS:
        if n == 1:
            break
        if gcd(n, prod) != 1:
            for p in part:
                if p * p > n:
                    break
                while n % p == 0:
                    out.append(p)
                    n //= p
                if n == 1:
                    break
    if n > 1:
        if out and n < out[-1]:
            # leftover could be prime below an extracted factor only when the
            # p*p>n break fired; _split still handles it, sort fixes order.
            pass
        _split(n, out)
    out.sort()
    return ' '.join(map(str, out))


def main():
    try:
        names = os.listdir('/input')
    except OSError:
        names = []
    if names:
        name = names[0]
        with open('/input/' + name, 'rb') as fh:
            data = fh.read().split()
        nums = list(map(int, data[1:1 + int(data[0])]))
        cache = {}
        lines = []
        for n in nums:
            line = cache.get(n)
            if line is None:
                line = factor_line(n)
                cache[n] = line
            lines.append(line)
        stem = name[:-3] if name.endswith('.in') else name
        with open('/output/' + stem + '.out', 'w') as fh:
            fh.write('\n'.join(lines) + '\n')
    else:
        import sys
        data = sys.stdin.buffer.read().split()
        if not data:
            return
        nums = list(map(int, data[1:1 + int(data[0])]))
        sys.stdout.write('\n'.join(factor_line(n) for n in nums) + '\n')


if __name__ == '__main__':
    main()
