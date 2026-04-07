"""Data cleaning utilities for standardizing and preparing datasets."""
import pandas as pd
import numpy as np


def smart_clean(df: pd.DataFrame, handle_missing: str = 'drop_rows') -> pd.DataFrame:
    """Clean and standardize DataFrame columns and values.
    
    Performs the following operations:
    - Standardizes column names (lowercase, replace spaces with underscores)
    - Removes duplicate rows
    - Handles missing values based on strategy
    - Strips whitespace from string columns
    
    Args:
        df (pd.DataFrame): Input DataFrame to clean.
        handle_missing (str): Strategy for handling missing values:
            - 'drop_rows': Drop rows with any missing values (default)
            - 'drop_cols': Drop columns with >50% missing values
            - 'keep': Keep missing values as-is
            
    Returns:
        pd.DataFrame: Cleaned DataFrame.
    """
    try:
        # Standardize column names
        df.columns = [col.strip().lower().replace(' ', '_') for col in df.columns]
        
        # Remove duplicate rows
        initial_rows = len(df)
        df = df.drop_duplicates()
        duplicates_removed = initial_rows - len(df)
        
        # Remove completely empty rows
        df = df.dropna(how='all')
        
        # Handle missing values
        if handle_missing == 'drop_rows':
            df = df.dropna()
        elif handle_missing == 'drop_cols':
            # Drop columns with >50% missing values
            missing_threshold = 0.5
            missing_pct = df.isnull().sum() / len(df)
            cols_to_drop = missing_pct[missing_pct > missing_threshold].index
            if len(cols_to_drop) > 0:
                df = df.drop(columns=cols_to_drop)
        # 'keep' strategy leaves missing values as-is
        
        # Strip whitespace from string columns
        for col in df.select_dtypes(include='object'):
            df[col] = df[col].astype(str).str.strip()
        
        return df
    except Exception as e:
        raise ValueError(f"Error during data cleaning: {str(e)}")