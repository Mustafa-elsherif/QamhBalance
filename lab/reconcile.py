import json
from . import DATA


def deviations(df):
    published = json.loads((DATA / "national.json").read_text())
    return {key: int(df[key].sum() - value) for key, value in published.items()}
