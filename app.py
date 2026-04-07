"""
Smart Data Cleaner Pro - Streamlit Application
A comprehensive data cleaning and analysis tool for CSV and Excel files.
"""
import streamlit as st
import pandas as pd
from typing import Optional

from core.cleaner import smart_clean
from core.transformer import detect_types
from core.analyzer import generate_summary, create_report
from utils.file_handler import load_file, merge_files

# ============================================================================
# Configuration and Constants
# ============================================================================
APP_TITLE = "Smart Data Cleaner Pro"
APP_ICON = "🚀"
MAX_FILE_SIZE_MB = 50  # Limit file uploads to 50MB

st.set_page_config(
    page_title=APP_TITLE,
    layout="wide",
    initial_sidebar_state="expanded"
)


# ============================================================================
# Caching and State Management
# ============================================================================
@st.cache_data
def _load_and_merge(files_tuple):
    """Cache file loading to avoid re-processing on reruns."""
    files_list = list(files_tuple)
    if len(files_list) > 1:
        return merge_files(files_list)
    else:
        return load_file(files_list[0])


# ============================================================================
# UI Functions
# ============================================================================
def display_header():
    """Display application header."""
    st.markdown(f"# {APP_ICON} {APP_TITLE}")
    st.markdown("Intelligent data cleaning and analysis in seconds")


def display_data_preview(df: pd.DataFrame):
    """Display data preview with metadata."""
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("Rows", len(df))
    with col2:
        st.metric("Columns", len(df.columns))
    with col3:
        st.metric("Missing Values", df.isnull().sum().sum())
    with col4:
        st.metric("Duplicates", df.duplicated().sum())
    
    st.dataframe(df.head(10), use_container_width=True)


def display_processing_controls() -> dict:
    """Display data processing controls and return selections."""
    st.subheader("Data Processing Pipeline")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        clean_data = st.checkbox("🧹 Smart Clean", value=False)
    with col2:
        detect_dtypes = st.checkbox("🔍 Detect Data Types", value=False)
    with col3:
        generate_analysis = st.checkbox("📊 Generate Report", value=False)
    
    # Missing value handling (shown only if cleaning is selected)
    missing_strategy = "drop_rows"
    if clean_data:
        missing_strategy = st.radio(
            "How to handle missing values:",
            ["drop_rows", "drop_cols", "keep"],
            help="drop_rows: Remove rows with any missing values\\n"
                 "drop_cols: Remove columns with >50% missing\\n"
                 "keep: Keep missing values as-is"
        )
    
    return {
        'clean': clean_data,
        'detect_types': detect_dtypes,
        'generate_report': generate_analysis,
        'missing_strategy': missing_strategy
    }


def download_button(df: pd.DataFrame, filename: str = "cleaned_data.csv"):
    """Display download button for processed data."""
    csv = df.to_csv(index=False)
    st.download_button(
        label="⬇️ Download Cleaned Data (CSV)",
        data=csv,
        file_name=filename,
        mime="text/csv",
        key=f"download_{filename}"
    )


# ============================================================================
# Main Application
# ============================================================================
def main():
    """Main application logic."""
    display_header()
    
    # File upload section
    st.subheader("📁 Upload Your Data")
    uploaded_files = st.file_uploader(
        "Upload CSV or Excel files",
        accept_multiple_files=True,
        type=['csv', 'xlsx', 'xls', 'txt']
    )
    
    if not uploaded_files:
        st.info("👆 Upload one or more CSV/Excel files to get started")
        return
    
    # Validate file sizes
    total_size_mb = sum(f.size for f in uploaded_files) / (1024 * 1024)
    if total_size_mb > MAX_FILE_SIZE_MB:
        st.error(f"❌ Total file size ({total_size_mb:.1f}MB) exceeds limit ({MAX_FILE_SIZE_MB}MB)")
        return
    
    # Load files with error handling
    try:
        with st.spinner("Loading files..."):
            df = _load_and_merge(tuple(uploaded_files))
        
        st.success(f"✅ Loaded {len(uploaded_files)} file(s) with {len(df)} rows and {len(df.columns)} columns")
    except ValueError as e:
        st.error(f"❌ Error loading files: {str(e)}")
        return
    except Exception as e:
        st.error(f"❌ Unexpected error: {str(e)}")
        return
    
    # Display preview
    st.subheader("📋 Data Preview")
    display_data_preview(df)
    
    # Processing controls
    controls = display_processing_controls()
    
    # Apply processing
    if controls['clean'] or controls['detect_types'] or controls['generate_report']:
        try:
            processed_df = df.copy()
            
            if controls['clean']:
                with st.spinner("Cleaning data..."):
                    processed_df = smart_clean(processed_df, handle_missing=controls['missing_strategy'])
                st.success("✅ Data cleaned successfully!")
            
            if controls['detect_types']:
                with st.spinner("Detecting data types..."):
                    processed_df = detect_types(processed_df)
                st.success("✅ Data types optimized!")
            
            # Show updated preview
            st.subheader("📊 Processed Data Preview")
            display_data_preview(processed_df)
            
            # Download button for processed data
            download_button(processed_df)
            
            # Generate report
            if controls['generate_report']:
                with st.spinner("Generating report..."):
                    summary = generate_summary(processed_df)
                    report = create_report(summary)
                
                st.subheader("📈 Analysis Report")
                st.text(report)
                
                # Additional visualization
                st.subheader("Column Data Types")
                st.bar_chart(processed_df.dtypes.value_counts())
        
        except Exception as e:
            st.error(f"❌ Error processing data: {str(e)}")
    else:
        # Show download for unprocessed data
        st.subheader("Download Options")
        download_button(df, "original_data.csv")


if __name__ == "__main__":
    main()
