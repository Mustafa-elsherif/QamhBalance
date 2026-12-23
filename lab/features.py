import numpy as np
from sklearn.preprocessing import StandardScaler


def features(d):
    return StandardScaler().fit_transform(
        np.column_stack([np.log1p(d.tons), d.tons / d.feddan, d.new_feddan / d.feddan])
    )
