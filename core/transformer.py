"""Data transformation utilities for type detection and conversion."""
import pandas as pd
import numpy as np
from typing import Dict


def detect_types(df: pd.DataFrame) -> pd.DataFrame:
    """Auto-detect and convert column data types intelligently.
    
    Attempts to convert columns to appropriate types (datetime, numeric, category)
    while preserving data integrity. Only converts if the majority of values
    can be successfully converted.
    
    Args:
        df (pd.DataFrame): Input DataFrame.
        
    Returns:
        pd.DataFrame: DataFrame with optimized data types.
    """
    df = df.copy()  # Avoid modifying original
    conversion_report = {}
    
    for col in df.columns:
        original_dtype = df[col].dtype
        
        # Skip if already numeric
        if pd.api.types.is_numeric_dtype(df[col]):
            conversion_report[col] = f"{original_dtype} -> {df[col].dtype} (no change)"
            continue
        
        # Try numeric conversion
        try:
            numeric_col = pd.to_numeric(df[col], errors='coerce')
            # Only convert if >80% of non-null values converted successfully
            non_null = df[col].notna().sum()
            converted_non_null = numeric_col.notna().sum()
            
            if non_null > 0 and (converted_non_null / non_null) > 0.8:
                df[col] = numeric_col
                conversion_report[col] = f"{original_dtype} -> numeric"
                continue
        except Exception:
            pass
        
        # Try datetime conversion
        try:
            datetime_col = pd.to_datetime(df[col], errors='coerce', infer_datetime_format=True)
            non_null = df[col].notna().sum()
            converted_non_null = datetime_col.notna().sum()
            
            if non_null > 0 and (converted_non_null / non_null) > 0.8:
                df[col] = datetime_col
                conversion_report[col] = f"{original_dtype} -> datetime"
                continue
        except Exception:
            pass
        
        # Try categorical conversion (if few unique values)
        if df[col].nunique() / len(df) < 0.05 and df[col].nunique() < 50:
            df[col] = df[col].astype('category')
            conversion_report[col] = f"{original_dtype} -> category"
        else:
            conversion_report[col] = f"{original_dtype} -> {df[col].dtype} (kept as object)"
    
    return df