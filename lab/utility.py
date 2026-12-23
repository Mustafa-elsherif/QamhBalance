import numpy as np


def utility(q, x, power):
    # A full block represents ten thousand tonnes
    return np.sum(q**power * np.log1p(10 * np.minimum(1, x * 10000 / q)))


def covered(q, x):
    return np.minimum(q, x * 10000)
