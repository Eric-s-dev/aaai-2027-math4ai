"""Private Gaussian confidence-rule sanity check. Run with Python 3 and NumPy."""
from math import erfc, log, sqrt
from fractions import Fraction
import numpy as np


def target(x):
    return x*x*(1-x**6) + x**3*(3-4*x**6)


def crossing():
    lo, hi = Fraction(984, 1000), Fraction(985, 1000)
    # On this decreasing piece compare f(x)+1 with the real cube root of 27/256.
    assert (1 + target(lo))**3 > Fraction(27, 256) > (1 + target(hi))**3
    lo, hi = float(lo), float(hi)
    for _ in range(50):
        mid = (lo + hi)/2
        if (1 + target(mid))**3 > 27/256:
            lo = mid
        else:
            hi = mid
    return (lo + hi)/2


def reference_stops(log_inverse_delta, s, rng, paths=4096):
    sums = np.zeros(paths)
    active = np.arange(paths)
    stops = np.empty(paths, dtype=int)
    n = 0
    while len(active):
        n += 1
        sums[active] += rng.standard_normal(len(active))
        center = sums[active] / n
        radius = sqrt(2*(log_inverse_delta + log(2*n*(n+1))) / n)
        # The confidence interval misses the entire wrong set (s,1].
        stop = (center + radius <= s) | (center - radius > 1)
        stops[active[stop]] = n
        active = active[~stop]
    return stops


if __name__ == '__main__':
    r = 2**(-1/3)
    b = 3*r*r/4
    s = crossing()
    assert abs(256*b**3-27) < 1e-12
    assert 1-(.804/.974)**2 > .31
    assert sqrt(2)*.984*(4*.984**6-1) > 3.66
    assert .5*erfc(1.66/sqrt(2)) < .05
    assert s*s/(r*r) > 1.53
    print(f'r={r:.9f} b={b:.9f} s={s:.9f} J/R={s*s/(r*r):.6f}')
    rng = np.random.default_rng(20261126)
    print('L=log(1/delta)   mean_tau    J*mean_tau/L    Monte_Carlo_SE_of_ratio')
    for level in (3, 10, 30, 100, 300, 1000):
        stops = reference_stops(level, s, rng)
        scale = s*s/(2*level)
        print(f'{level:5} {stops.mean():14.3f} {scale*stops.mean():14.4f} '
              f'{scale*stops.std(ddof=1)/sqrt(len(stops)):17.4f}')
