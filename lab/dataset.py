from . import DATA
from hashlib import sha256
import pandas as pd


def load():
    p = DATA / "wheat.csv"
    if (
        sha256(p.read_bytes()).hexdigest()
        != "580929900bb3ddb9af108568a01c078e13c12eb7cbc2d86fa58f7c4cc9d3fd2f"
    ):
        raise ValueError("Unexpected dataset version")
    d = pd.read_csv(p)
    if d.isna().any().any() or d.duplicated(["zone"]).any():
        raise ValueError("Missing cells or duplicate keys")
    return d
