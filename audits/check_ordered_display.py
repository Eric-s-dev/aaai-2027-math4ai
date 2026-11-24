"""Exact cross-check against the independent disjunctive solver; requires z3-solver."""
from fractions import Fraction as Q
from itertools import product

from optimal_display import optimal_display
from ordered_display import DisplayTable


def witness_cost(final, rows):
    # Independent of the adjacent-gap formula: evaluate the best admissible
    # display at each row boundary against the nearest unrestricted display.
    return max((min(abs(x - h) for h in final if l <= h <= r)
                - min(abs(x - h) for h in final)
                for l, r in rows for x in (l, r)), default=0)


def check(old, rows):
    table = DisplayTable(old, rows)
    costs = []
    for k in range(2 * len(rows) + 1):
        cost = Q(optimal_display(old, rows, k)["worst_excess"])
        got = table.solve(k=k)
        assert Q(got["worst_excess"]) == cost, (old, rows, k, got, cost)
        assert got["minimum_additions"] <= k
        assert witness_cost(list(map(Q, got["display"])), rows) == cost
        costs.append(cost)
        if cost == 0:
            break
    budgets = set(costs) | {(a+b)/2 for a, b in zip(costs, costs[1:])} | {costs[0]+1}
    for t in budgets:
        got = table.solve(tolerance=t)
        assert got["minimum_additions"] == next(i for i, c in enumerate(costs) if c <= t)
        assert witness_cost(list(map(Q, got["display"])), rows) <= t
    return len(costs), len(budgets)


def cases():
    # Every strictly ordered placement of any subset of four integer sites
    # as ends or starts; equivalent tables have the same internal constraints.
    for types in product((0, 1, 2), repeat=4):
        used = [t for t in types if t]
        if used == sorted(used):
            yield [0, 5], [(0, i) if t == 1 else (i, 5)
                           for i, t in enumerate(types, 1) if t]
    yield [0, 30], [(0, 1), (4, 30), (7, 30), (10, 30), (16, 30), (20, 30), (23, 30)]
    yield [0, 30], [(0, 26), (0, 23), (0, 20), (0, 14), (0, 10), (0, 7), (29, 30)]
    yield [0, 20], [(0, 8), (0, 16), (17, 20)]
    yield [0, 15, 20], [(0, 8), (0, 16), (17, 20)]
    yield [0, 20, 40], [(0, 8), (0, 16), (17, 36), (38, 40)]
    yield [0, 1, 2], [(Q(1, 10), Q(9, 5))]
    yield [-5, 0, 7], [(-6, -3), (-2, 0), (-2, 3), (4, 8), (7, 7)]
    yield [0, 2], [(0, 1), (0, 1), (0, 0), (2, 2)]
    yield [1], [(0, 1), (1, 2)]
    yield [0, Q(10, 3)], [(0, Q(4, 5)), (0, Q(8, 3)), (Q(17, 6), Q(10, 3))]


if __name__ == "__main__":
    slots = budgets = tables = 0
    for old, rows in cases():
        s, b = check(old, rows)
        slots += s
        budgets += b
        tables += 1
    try:
        DisplayTable([0, 3], [(0, 1), (1, 3)])
    except ValueError:
        pass
    else:
        raise AssertionError("A shared boundary requires a shared display.")
    print(f"{tables} tables, {slots} exact slot optima, {budgets} inverse budgets verified")
