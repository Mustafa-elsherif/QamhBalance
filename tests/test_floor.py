"""Independent integer solver with physical tonne flows."""

from unittest import TestCase
import json
import numpy as np
from scipy.optimize import Bounds, LinearConstraint, milp
from lab.floor import build, solve, paths
from lab import SITE
from lab.dataset import load


def reference(d, shock, block, budget):
    n = len(d)
    # x = [module counts, credited tonnes, covered fraction].
    total = np.r_[np.ones(n), np.zeros(n + 1)]
    volume = np.column_stack([block * np.eye(n), -np.eye(n), np.zeros(n)])
    limits = [
        LinearConstraint(total, budget, budget),
        LinearConstraint(volume, 0, np.inf),
    ]
    for region in d.region.unique():
        mask = (d.region == region).to_numpy()
        hi = (d.tons + d.new_tons * shock / 100)[mask].sum()
        limits.append(LinearConstraint(np.r_[np.zeros(n), mask, -hi], 0, np.inf))
    upper = np.r_[np.full(n, budget), d.tons - d.new_tons * shock / 100, 1]
    result = milp(
        np.r_[np.zeros(2 * n), -1],
        integrality=np.r_[np.ones(n), np.zeros(n + 1)],
        bounds=Bounds(0, upper),
        constraints=limits,
        options={"mip_rel_gap": 0.0, "time_limit": 12},
    )
    assert result.success
    return -result.fun


class FloorTests(TestCase):
    def test_reference(self):
        d = load()
        for s, b, k in [
            (20, 10000, 60),
            (0, 5000, 10),
            (30, 20000, 150),
            (10, 5000, 45),
        ]:
            curves, _, _ = paths(d, s, b, k)
            x, v = solve(curves, len(d), k)
            self.assertEqual(x.sum(), k)
            self.assertAlmostEqual(float(v), reference(d, s, b, k), places=6)

    def test_bundle(self):
        cases = build(load())
        self.assertEqual(len(cases["plans"]), 348)
        self.assertEqual(cases, json.loads((SITE / "floor.json").read_text()))
        for k, (plan, base) in cases["plans"].items():
            self.assertGreaterEqual(plan["floor"], base["floor"])
            self.assertEqual(sum(plan["lots"]), int(k.split("-")[-1]))
