from .features import features
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score


def partition(d):
    x = features(d)
    scores = {}
    fits = {}
    for k in [2, 3, 4, 5, 6]:
        fits[k] = KMeans(n_clusters=k, n_init=20, random_state=42).fit(x)
        scores[k] = round(
            float(
                silhouette_score(
                    x, fits[k].labels_, sample_size=min(1200, len(x)), random_state=21
                )
            ),
            5,
        )
    k = max(scores, key=scores.get)
    return fits[k], scores
