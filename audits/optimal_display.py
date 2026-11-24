"""Exact finite-table optimizer. Requires z3-solver.

Pass a JSON object on stdin, for example
{"display":[0,20],"rows":[[0,8],[0,16],[17,20]],"k":2}
Decimals and quoted fractions are read exactly. Costs use the final display.
"""

import json
import sys
from fractions import Fraction
from itertools import combinations_with_replacement

import z3


def optimal_display(display, rows, k):
    old = sorted(set(map(Fraction, display)))
    rows = [(Fraction(left), Fraction(right)) for left, right in rows]
    if not old or type(k) is not int or k < 0 or any(a > b for a, b in rows):
        raise ValueError("Expected a nonempty display, closed intervals and integer k >= 0.")

    # Duplicates let the model use fewer than k new display values.
    levels = [z3.Real(f"h_{i}") for i in range(len(old) + k)]
    problem = z3.Optimize()
    budget = z3.Real("excess")
    problem.add(budget >= 0)
    for value in old:
        problem.add(z3.Or([v == value for v in levels]))
    problem.add(levels[0] >= min([old[0]] + [a for a, _ in rows]))
    problem.add(levels[-1] <= max([old[-1]] + [b for _, b in rows]))

    # Repair any row intersections that the old display does not already hit.
    for first, second in combinations_with_replacement(rows, 2):
        lo, hi = max(first[0], second[0]), min(first[1], second[1])
        if lo <= hi and not any(lo <= value <= hi for value in old):
            problem.add(z3.Or([z3.And(v >= lo, v <= hi) for v in levels]))

    for lower, upper in zip(levels, levels[1:]):
        problem.add(lower <= upper)
        for left, right in rows:
            # A row endpoint constrains the cost only inside an open gap.
            problem.add(z3.Or(left <= lower, left >= upper,
                              lower + upper - 2 * left <= budget))
            problem.add(z3.Or(right <= lower, right >= upper,
                              2 * right - lower - upper <= budget))

    objective = problem.minimize(budget)
    status = problem.check()
    if status == z3.unsat:
        return {"feasible": False}
    if status != z3.sat:
        raise RuntimeError(problem.reason_unknown())
    model = problem.model()
    optimum = Fraction(objective.lower().as_string())
    assert model.eval(budget).as_fraction() == optimum
    final = sorted({model.eval(v).as_fraction() for v in levels})
    return {"feasible": True, "added": [str(v) for v in final if v not in old],
            "display": list(map(str, final)), "worst_excess": str(optimum)}


if __name__ == "__main__":
    print(json.dumps(optimal_display(**json.load(sys.stdin, parse_float=Fraction))))
