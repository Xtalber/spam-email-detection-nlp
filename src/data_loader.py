"""Data loader for Spam Email Detection (UCI Spambase)."""
from pathlib import Path
import pandas as pd
from sklearn.datasets import fetch_openml


def load_data(data_dir: Path | None = None) -> tuple[pd.DataFrame, str]:
    ds = fetch_openml(name="spambase", version=1, as_frame=True, parser="auto")
    df = ds.frame.copy()
    target_col = ds.target.name if ds.target is not None else df.columns[-1]
    df[target_col] = pd.to_numeric(df[target_col], errors="coerce").astype(int)
    return df, target_col
