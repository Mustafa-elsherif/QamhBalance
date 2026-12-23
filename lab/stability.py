from .features import features
from sklearn.cluster import KMeans
from sklearn.metrics import adjusted_rand_score
import numpy as np


def stress(d, model):
    x = features(d)
    rng = np.random.default_rng(23)
    return [
        round(
            adjusted_rand_score(
                model.labels_,
                KMeans(n_clusters=model.n_clusters, n_init=10, random_state=j)
                .fit(x[rng.choice(len(d), len(d))])
                .predict(x),
            ),
            5,
        )
        for j in range(20)
    ]
