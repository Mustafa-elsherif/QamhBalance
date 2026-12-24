"""A conservative regional coverage certificate for a pre-harvest investment."""

from fractions import Fraction
from itertools import product
import json
import numpy as np
from . import SITE
from .dataset import load
from .design import proportional


def paths(frame, shock, block, limit):
    # Integer hundredths of a tonne keep all comparisons exact.
    lo = frame.tons.to_numpy() * 100 - frame.new_tons.to_numpy() * shock
    hi = frame.tons.to_numpy() * 100 + frame.new_tons.to_numpy() * shock
    curves = {}
    for name in frame.region.unique():
        ix = np.flatnonzero((frame.region == name).to_numpy())
        shares = [Fraction(0)]
        picks = []
        assigned = np.zeros(len(ix), dtype=int)
        for _ in range(limit):
            gains = np.minimum(
                block * 100, np.maximum(lo[ix] - assigned * block * 100, 0)
            )
            winner = max(
                range(len(ix)),
                key=lambda j: (
                    gains[j],
                    Fraction(int(lo[ix[j]]), int(assigned[j] + 1)),
                ),
            )
            assigned[winner] += 1
            picks.append(int(ix[winner]))
            shares.append(shares[-1] + Fraction(int(gains[winner]), int(hi[ix].sum())))
        curves[name] = (shares, picks)
    return curves, lo, hi


def solve(curves, n, budget):
    # For each candidate floor, each region needs its first qualifying prefix.
    from bisect import bisect_left

    candidates = sorted(
        {v for shares, _ in curves.values() for v in shares[: budget + 1]}
    )

    def cost(v):
        return sum(bisect_left(shares, v) for shares, _ in curves.values())

    best = max(v for v in candidates if cost(v) <= budget)
    assigned = {k: bisect_left(shares, best) for k, (shares, _) in curves.items()}
    while sum(assigned.values()) < budget:
        k = min(curves, key=lambda k: curves[k][0][assigned[k]])
        assigned[k] += 1
    x = np.zeros(n, dtype=int)
    for k, count in assigned.items():
        for idx in curves[k][1][:count]:
            x[idx] += 1
    return x, best


def assess(d, x, lo, hi, block):
    volume = np.minimum(x * block * 100, lo)
    rows = []
    for region in d.region.unique():
        ix = (d.region == region).to_numpy()
        rows.append(
            [
                region,
                int(x[ix].sum()),
                round(float(volume[ix].sum() / hi[ix].sum() * 100), 4),
                round(float(volume[ix].sum() / 100), 2),
            ]
        )
    return dict(
        floor=min(r[2] for r in rows),
        tons=float(volume.sum() / 100),
        regions=rows,
        lots=x.tolist(),
    )


def build(d):
    plans = {}
    for shock, block in product([0, 10, 20, 30], [5000, 10000, 20000]):
        curves, lo, hi = paths(d, shock, block, 150)
        for budget in range(10, 151, 5):
            x, bound = solve(curves, len(d), budget)
            base = proportional(d.tons.to_numpy(), budget)
            robust = assess(d, x, lo, hi, block)
            assert (
                abs(robust["floor"] - 100 * float(bound)) <= 0.000051
                and x.sum() == budget
            )
            plans[f"{shock}-{block}-{budget}"] = [
                robust,
                assess(d, base, lo, hi, block),
            ]
    return dict(
        zones=d[["zone", "region", "tons", "new_tons"]].values.tolist(), plans=plans
    )


if __name__ == "__main__":
    bundle = build(load())
    (SITE / "floor.json").write_text(
        json.dumps(bundle, ensure_ascii=False, separators=(",", ":")) + "\n"
    )
    print(bundle["plans"]["20-10000-60"])
    print(
        len(bundle["plans"]),
        sum(a["floor"] > b["floor"] for a, b in bundle["plans"].values()),
    )
