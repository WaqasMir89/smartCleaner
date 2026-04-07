"""File handling utilities for data loading and merging."""
import pandas as pd
from typing import List
import streamlit as st


def load_file(uploaded_file) -> pd.DataFrame:
    """Load CSV or Excel file into a DataFrame.
    
    Args:
        uploaded_file: A Streamlit uploaded file object.
        
    Returns:
        pd.DataFrame: The loaded data.
        
    Raises:
        ValueError: If file type is not supported or file is corrupted.
    """
    try:
        if uploaded_file.name.endswith('.xlsx'):
            return pd.read_excel(uploaded_file)
        elif uploaded_file.name.endswith(('.csv', '.txt')):
            try:
                return pd.read_csv(uploaded_file, encoding='utf-8')
            except UnicodeDecodeError:
                uploaded_file.seek(0)
                return pd.read_csv(uploaded_file, encoding='latin-1')
        else:
            raise ValueError(f"Unsupported file type: {uploaded_file.name}. Supported: CSV, XLSX")
    except Exception as e:
        raise ValueError(f"Error reading file {uploaded_file.name}: {str(e)}")


def merge_files(files: List) -> pd.DataFrame:
    """Merge multiple DataFrames into one.
    
    Args:
        files: List of uploaded file objects.
        
    Returns:
        pd.DataFrame: Concatenated data from all files.
        
    Raises:
        ValueError: If merging fails due to incompatible schemas.
    """
    try:
        dfs = [load_file(f) for f in files]
        if not dfs:
            raise ValueError("No files to merge.")
        
        # Check column compatibility
        first_cols = set(dfs[0].columns)
        for i, df in enumerate(dfs[1:], 1):
            extra_cols = set(df.columns) - first_cols
            missing_cols = first_cols - set(df.columns)
            if extra_cols or missing_cols:
                st.warning(f"File {i+1} has mismatched columns. Will align on common columns.")
        
        return pd.concat(dfs, ignore_index=True, sort=False)
    except Exception as e:
        raise ValueError(f"Error merging files: {str(e)}")
