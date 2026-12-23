from unittest import TestCase
import numpy as np
from lab.design import allocate


class DesignTests(TestCase):
    def test_small_system(self):

        from itertools import product
        from lab.utility import utility

        q = np.array([18000, 32000, 42000])
        for p in [0.5, 0.75, 1]:
            for count in range(1, 7):
                best = max(
                    utility(q, np.array(x), p)
                    for x in product(range(count + 1), repeat=3)
                    if sum(x) == count
                )
                self.assertAlmostEqual(best, utility(q, allocate(q, count, p), p))
