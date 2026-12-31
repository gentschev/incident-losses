"""Tail statistics for loss data. Standard library only.

Above a threshold u, heavy-tailed losses are roughly Pareto: P(X > x | X > u) = (u / x) ** alpha.
A smaller alpha is a heavier tail. xi = 1 / alpha is the shape parameter of the generalised Pareto
distribution that insurance catastrophe models use. At xi >= 0.5 the variance is infinite; at xi >= 1
the mean is.

This is the simplest fit: one exponent and nothing else. The interval covers chance alone. It says nothing about incidents
that were never found, about errors in the single estimates, or about an assumption that several estimates share.
"""
import math, random

MIN_FIT = 10          # no fit is reported on fewer losses. With 5 to 9 the interval is biased, because resamples with fewer than 5 have to be dropped


def alpha_mle(xs, u):
    """Maximum-likelihood Pareto exponent above u, with the small-sample correction (n-1)/n."""
    t = [x for x in xs if x >= u]
    n = len(t)
    if n < 5:
        return None
    s = sum(math.log(x / u) for x in t)
    if s <= 0:
        return None
    a = (n - 1) / s
    return {"n": n, "alpha": a, "xi": 1 / a, "alpha_lo": a * (1 - 1.645 / math.sqrt(n)), "alpha_hi": a * (1 + 1.645 / math.sqrt(n)),
            "max": max(t)}


def bootstrap(xs, u, reps=1000, seed=1):
    """90% percentile interval for alpha, resampling whole incidents (threshold fixed)."""
    rng, n = random.Random(seed), len(xs)
    out = []
    for _ in range(reps):
        r = alpha_mle([xs[rng.randrange(n)] for _ in range(n)], u)
        if r: out.append(r["alpha"])
    out.sort()
    return (out[int(.05 * len(out))], out[int(.95 * len(out)) - 1]) if len(out) > 50 else (None, None)


def poisson_ci(k, level=0.90):
    """Exact (Garwood) interval for a Poisson mean given k events, by bisection."""
    a = (1 - level) / 2
    def cdf(k, m):
        t = s = math.exp(-m)
        for i in range(1, k + 1):
            t *= m / i; s += t
        return s
    def solve(f):
        lo, hi = 0.0, max(20.0, 4.0 * k + 20)
        for _ in range(100):
            mid = (lo + hi) / 2
            lo, hi = (mid, hi) if f(mid) else (lo, mid)
        return (lo + hi) / 2
    low = 0.0 if k == 0 else solve(lambda m: 1 - cdf(k - 1, m) < a)
    return low, solve(lambda m: cdf(k, m) > a)


if __name__ == "__main__":        # self-check on simulated Pareto data and known Poisson limits
    rng = random.Random(0)
    for a in (0.8, 1.5):
        xs = [rng.random() ** (-1 / a) for _ in range(20000)]
        assert abs(alpha_mle(xs, 1)["alpha"] - a) < 0.03 and abs(alpha_mle(xs, 5)["alpha"] - a) < 0.08
    lo, hi = poisson_ci(3, 0.90)
    assert abs(lo - 0.8177) < 0.001 and abs(hi - 7.7537) < 0.001
    print("tail.py self-check passed")
