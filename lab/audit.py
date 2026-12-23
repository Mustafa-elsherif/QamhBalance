from .dataset import load
import pandas as pd


def audit():
    d = load()
    report = {
        "rows": len(d),
        "columns": list(d),
        "summary": d.describe().round(4).to_dict(),
    }

    from .reconcile import deviations

    report["differences"] = deviations(d)
    assert (d.tons >= d.new_tons).all() and (d.feddan >= d.new_feddan).all()
    report["production_hhi"] = float(((d.tons / d.tons.sum()) ** 2).sum())

    return report
