import numpy as np


def allocate(q, count, power):
    def f(x):
        return q**power * np.log1p(10 * np.minimum(1, x * 10000 / q))

    x = np.zeros(len(q), int)
    for _ in range(count):
        x[np.argmax(f(x + 1) - f(x))] += 1
    return x


def proportional(q, count):
    raw = count * q / q.sum()
    x = np.floor(raw).astype(int)
    x[np.argsort(x - raw)[: count - x.sum()]] += 1
    return x
