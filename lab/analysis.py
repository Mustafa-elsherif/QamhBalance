from .segments import partition
from .stability import stress


def analyze(d):
    model, scores = partition(d)
    labeled = d.assign(cluster=model.labels_)
    return dict(
        k=model.n_clusters,
        silhouette=scores,
        bootstrap_ari=stress(d, model),
        profiles=labeled.groupby("cluster")
        .mean(numeric_only=True)
        .round(4)
        .to_dict("index"),
        labels=model.labels_.tolist(),
    )
