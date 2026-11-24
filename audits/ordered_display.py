"""Exact augmentation for an initially compatible finite table. Standard library only.

Input JSON: {"display":[0,20],"rows":[[0,8],[0,16],[17,20]],"tolerance":0}
Replace "tolerance" by "k":2 to optimize for a slot budget. Decimals and quoted
fractions are exact. The comparison is to nearest rounding on the final display.
"""
from bisect import bisect_left
from fractions import Fraction
from itertools import combinations_with_replacement
from math import lcm
import json
import sys


def last_inside(points, x, y):
    i = bisect_left(points, y) - 1
    if i >= 0 and points[i] > x:
        return points[i]
    return None


def cells(knots):
    for i, x in enumerate(knots):
        yield x, x, x
        if i + 1 < len(knots):
            y = knots[i + 1]
            yield x, y, (x + y) / 2


def left_options(d, ends, cut, budget):
    """Shortest anchored prefixes, then the possible locations of a free site."""
    anchors = [d, *ends]
    paths = [[d]]
    for j, y in enumerate(ends, 1):
        parents = []
        for i, x in enumerate(anchors[:j]):
            r = last_inside(ends, x, y)
            if r is None or 2 * r - x - y <= budget:
                parents.append(i)
        parent = min(parents, key=lambda i: len(paths[i]))
        paths.append([*paths[parent], y])

    for lo, hi, mid in cells([*anchors, cut]):
        for p, path in zip(anchors, paths):
            if p > mid:
                break
            r = last_inside(ends, p, mid)
            lower = lo if r is None else max(lo, 2 * r - budget - p)
            if lower <= hi:
                yield lower, hi, mid, path


class Gap:
    def __init__(self, d, e, ends, starts):
        self.d, self.e = d, e
        self.ends = sorted(ends)
        # Reflection lets starts on the right use the same prefix recurrence.
        self.reflected = sorted(-x for x in starts)
        last_end = max(ends, default=d)
        first_start = min(starts, default=e)
        self.cut = (last_end + first_start) / 2
        self.old_cost = max(0, 2 * last_end - d - e, d + e - 2 * first_start)

    def additions(self, budget):
        if self.old_cost <= budget:
            return []
        left = list(left_options(self.d, self.ends, self.cut, budget))
        right = list(left_options(-self.e, self.reflected, -self.cut, budget))
        best = None
        for amin, amax, amid, prefix in left:
            r = last_inside(self.ends, amid, self.e)
            for neg_hi, neg_lo, neg_mid, suffix in right:
                bmin, bmax = -neg_lo, -neg_hi
                neg_l = last_inside(self.reflected, neg_mid, -self.d)
                low, high = amin + bmin, amax + bmax
                if r is not None:
                    low = max(low, 2 * r - budget)
                if neg_l is not None:
                    high = min(high, -2 * neg_l + budget)
                if low > high:
                    continue
                a = max(amin, low - bmax)
                b = low - a
                chain = [*prefix, a, b, *(-x for x in reversed(suffix))]
                added = list(dict.fromkeys(chain))[1:-1]
                if best is None or len(added) < len(best):
                    best = added
        assert best is not None  # all row endpoints always attain zero excess
        return best


class DisplayTable:
    def __init__(self, display, rows):
        self.old = sorted(set(map(Fraction, display)))
        rows = [(Fraction(l), Fraction(r)) for l, r in rows]
        if not self.old or any(l > r for l, r in rows):
            raise ValueError("Supply a nonempty display and closed intervals.")
        for first, second in combinations_with_replacement(rows, 2):
            l, r = max(first[0], second[0]), min(first[1], second[1])
            pos = bisect_left(self.old, l)
            if l <= r and (pos == len(self.old) or self.old[pos] > r):
                raise ValueError("Old display misses a row intersection; use optimal_display.py for repair.")
        self.gaps = []
        for d, e in zip(self.old, self.old[1:]):
            self.gaps.append(Gap(d, e, {r for _, r in rows if d < r < e},
                                 {l for l, _ in rows if d < l < e}))
        self.denominator = lcm(*(v.denominator for v in self.old),
                               *(v.denominator for row in rows for v in row))

    def minimum(self, budget):
        return [x for gap in self.gaps for x in gap.additions(budget)]

    def result(self, added):
        return {"added": list(map(str, added)), "minimum_additions": len(added),
                "display": list(map(str, sorted(self.old + added)))}

    def solve(self, tolerance=None, k=None):
        if (tolerance is None) == (k is None):
            raise ValueError("Supply exactly one of tolerance or k.")
        if tolerance is not None:
            budget = Fraction(tolerance)
            if budget < 0:
                raise ValueError("Tolerance must be nonnegative.")
            return dict(self.result(self.minimum(budget)), tolerance=str(budget))
        if type(k) is not int or k < 0:
            raise ValueError("k must be a nonnegative integer.")
        # After scaling coordinates by twice their common denominator, a bridge LP has 3 variables, integral
        # right sides, and subdeterminants of absolute value at most 5.
        scale = 120 * self.denominator
        low = -1
        high = int(scale * max((gap.old_cost for gap in self.gaps), default=0))
        while high - low > 1:
            mid = (low + high) // 2
            if len(self.minimum(Fraction(mid, scale))) <= k:
                high = mid
            else:
                low = mid
        optimum = Fraction(high, scale)
        return dict(self.result(self.minimum(optimum)), worst_excess=str(optimum))


if __name__ == "__main__":
    data = json.load(sys.stdin, parse_float=Fraction)
    table = DisplayTable(data.pop("display"), data.pop("rows"))
    print(json.dumps(table.solve(**data)))
