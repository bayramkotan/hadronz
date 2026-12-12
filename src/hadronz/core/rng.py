"""mulberry32 — the same 32-bit generator in Python, JavaScript and Rust, so one seed gives
the same collisions, the same detector noise and the same Higgs histogram everywhere.

Every sampler below draws a fixed number of uniforms in a fixed order; the ports copy that
order exactly (tests/golden.json checks it).
"""
import math

_M32 = 0xFFFFFFFF


def _imul(a: int, b: int) -> int:
    return (a * b) & _M32


class Rng:
    __slots__ = ("s",)

    def __init__(self, seed: int = 1):
        self.s = int(seed) & _M32

    def next(self) -> float:
        """Uniform in [0, 1)."""
        self.s = (self.s + 0x6D2B79F5) & _M32
        t = self.s
        t = _imul(t ^ (t >> 15), t | 1)
        t ^= (t + _imul(t ^ (t >> 7), t | 61)) & _M32
        return ((t ^ (t >> 14)) & _M32) / 4294967296.0

    def uniform(self, a: float, b: float) -> float:
        return a + (b - a) * self.next()

    def gauss(self, mu: float = 0.0, sigma: float = 1.0) -> float:
        """Box–Muller, one value per call (two uniforms)."""
        u1 = self.next()
        u2 = self.next()
        r = math.sqrt(-2.0 * math.log(1.0 - u1))
        return mu + sigma * r * math.cos(2.0 * math.pi * u2)

    def expo(self, mean: float) -> float:
        return -mean * math.log(1.0 - self.next())

    def breit_wigner(self, m: float, w: float, lo: float, hi: float) -> float:
        """Cauchy (non-relativistic Breit–Wigner) truncated to [lo, hi] by rejection."""
        if w <= 0.0:
            return m
        for _ in range(1000):
            x = m + 0.5 * w * math.tan(math.pi * (self.next() - 0.5))
            if lo <= x <= hi:
                return x
        return m

    def poisson(self, lam: float) -> int:
        if lam <= 0.0:
            return 0
        if lam < 30.0:
            limit = math.exp(-lam)
            k = 0
            p = 1.0
            while True:
                p *= self.next()
                if p <= limit:
                    return k
                k += 1
        return max(0, int(math.floor(self.gauss(lam, math.sqrt(lam)) + 0.5)))

    def choice(self, weights) -> int:
        total = sum(weights)
        x = self.next() * total
        acc = 0.0
        for i, w in enumerate(weights):
            acc += w
            if x < acc:
                return i
        return len(weights) - 1
