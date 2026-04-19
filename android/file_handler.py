from pathlib import Path
from typing import List

import pandas as pd


def load_file_from_path(file_path: str) -> pd.DataFrame:
    """Load a CSV or Excel file from a local filesystem path."""
    path = Path(file_path)
    if not path.exists():
        raise ValueError(f"File not found: {file_path}")

    suffix = path.suffix.lower()
    if suffix in ['.xlsx', '.xls']:
        return pd.read_excel(path)
    elif suffix in ['.csv', '.txt']:
        try:
            return pd.read_csv(path, encoding='utf-8')
        except UnicodeDecodeError:
            return pd.read_csv(path, encoding='latin-1')
    else:
        raise ValueError(f"Unsupported file extension: {path.suffix}. Allowed: CSV, XLSX, XLS, TXT")


def merge_files_from_paths(paths: List[str]) -> pd.DataFrame:
    """Load multiple files and merge them into a single DataFrame."""
    dfs = [load_file_from_path(path) for path in paths]
    if not dfs:
        raise ValueError('No files selected.')

    first_cols = list(dfs[0].columns)
    for index, df in enumerate(dfs[1:], start=1):
        extra_cols = set(df.columns) - set(first_cols)
        missing_cols = set(first_cols) - set(df.columns)
        if extra_cols or missing_cols:
            dfs[index] = df.reindex(columns=first_cols)

    return pd.concat(dfs, ignore_index=True, sort=False)


def save_df_to_csv(df, file_path: str) -> str:
    """Save a DataFrame to a CSV file on local storage."""
    path = Path(file_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(path, index=False)
    return str(path)
