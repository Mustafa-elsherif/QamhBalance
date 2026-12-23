from unittest import TestCase
from lab.dataset import load
from lab.features import features
import numpy as np


class FeatureTests(TestCase):
    def test_features(self):
        d = load()

        x = features(d)
        np.testing.assert_allclose(x.mean(0), 0, atol=1e-8)
        np.testing.assert_allclose(x.std(0), 1)
