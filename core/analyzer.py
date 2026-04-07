"""Data analysis utilities for generating summaries and reports."""
import pandas as pd
from typing import Dict, Any


def generate_summary(df: pd.DataFrame) -> Dict[str, Any]:
    """Generate comprehensive data summary statistics.
    
    Args:
        df (pd.DataFrame): Input DataFrame.
        
    Returns:
        dict: Summary containing rows, columns, missing values, and statistics.
    """
    summary = {}
    
    summary['rows'] = len(df)
    summary['columns'] = len(df.columns)
    summary['column_names'] = list(df.columns)
    summary['data_types'] = df.dtypes.astype(str).to_dict()
    
    # Missing values analysis
    missing_info = df.isnull().sum()
    summary['missing_values'] = missing_info[missing_info > 0].to_dict()
    summary['missing_percentage'] = {
        col: f"{(count/len(df)*100):.2f}%" 
        for col, count in summary['missing_values'].items()
    }
    
    # Numeric statistics
    numeric_cols = df.select_dtypes(include='number')
    if not numeric_cols.empty:
        summary['totals'] = numeric_cols.sum().to_dict()
        summary['averages'] = numeric_cols.mean().to_dict()
        summary['mins'] = numeric_cols.min().to_dict()
        summary['maxs'] = numeric_cols.max().to_dict()
    
    # Categorical analysis
    categorical_cols = df.select_dtypes(include='object')
    summary['unique_counts'] = {col: df[col].nunique() for col in categorical_cols.columns}
    
    return summary


def create_report(summary: Dict[str, Any]) -> str:
    """Create a formatted text report from summary statistics.
    
    Args:
        summary (dict): Summary statistics from generate_summary().
        
    Returns:
        str: Formatted report text.
    """
    report = f"""
{'='*50}
SMART DATA ANALYSIS REPORT
{'='*50}

DATASET OVERVIEW
----------------
Rows: {summary['rows']}
Columns: {summary['columns']}
Column Names: {', '.join(summary['column_names'])}

DATA TYPES
----------
"""
    
    for col, dtype in summary['data_types'].items():
        report += f"{col}: {dtype}\n"
    
    if summary['missing_values']:
        report += f"""
MISSING VALUES
--------------
"""
        for col, count in summary['missing_values'].items():
            pct = summary['missing_percentage'].get(col, 'N/A')
            report += f"{col}: {count} ({pct})\n"
    else:
        report += "\nMISSING VALUES: None\n"
    
    if 'totals' in summary and summary['totals']:
        report += f"""
NUMERIC STATISTICS
------------------
Totals:
"""
        for col, total in summary['totals'].items():
            report += f"  {col}: {total:.2f}\n"
        
        report += "\nAverages:\n"
        for col, avg in summary['averages'].items():
            report += f"  {col}: {avg:.2f}\n"
        
        if 'mins' in summary:
            report += "\nMinimums:\n"
            for col, val in summary['mins'].items():
                report += f"  {col}: {val:.2f}\n"
        
        if 'maxs' in summary:
            report += "\nMaximums:\n"
            for col, val in summary['maxs'].items():
                report += f"  {col}: {val:.2f}\n"
    
    if 'unique_counts' in summary and summary['unique_counts']:
        report += f"""
CATEGORICAL ANALYSIS
--------------------
Unique Value Counts:
"""
        for col, count in summary['unique_counts'].items():
            report += f"  {col}: {count} unique values\n"
    
    report += f"\n{'='*50}\n"
    return report
