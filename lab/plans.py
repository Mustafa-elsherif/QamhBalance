import numpy as np
from .design import allocate, proportional
from .utility import covered, utility


def plans(d):
    for i, count in enumerate([60, 20, 100, 150]):
        for j, power in enumerate([0.75, 1, 0.5]):
            for k, shock in enumerate([0, -0.2, 0.2]):
                q = (d.tons + shock * d.new_tons).values
                x = allocate(q, count, power)
                ref = proportional(q, count)
                a, b = covered(q, x), covered(q, ref)
                gain = 100 * (utility(q, x, power) / utility(q, ref, power) - 1)
                rows = [
                    [
                        d.zone[t],
                        x[t],
                        ref[t],
                        round(q[t]),
                        round(a[t]),
                        round(100 * a[t] / q[t], 1),
                        d.region[t],
                    ]
                    for t in np.argsort(-q)
                ]
                yield (
                    [i, j, k],
                    dict(
                        kpi=[
                            sum(x),
                            np.count_nonzero(x),
                            round(a.sum()),
                            round(gain, 2),
                        ],
                        rows=rows,
                        plot=[r[:3] for r in rows[:10]],
                        details={
                            "proportional_tons": b.sum(),
                            "objective": utility(q, x, power),
                        },
                    ),
                )
