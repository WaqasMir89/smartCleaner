# Smart Data Cleaner Pro 🚀

A comprehensive, intelligent data cleaning and analysis tool built with Streamlit. Quickly clean, transform, and analyze your CSV and Excel datasets without writing code.

## Features

### 🧹 Smart Data Cleaning
- **Column Standardization**: Automatically normalize column names (lowercase, remove spaces)
- **Duplicate Removal**: Detect and remove exact duplicate rows
- **Missing Value Handling**: Multiple strategies for handling missing data:
  - Drop rows with missing values
  - Drop columns with >50% missing data
  - Keep missing values as-is
- **Whitespace Cleaning**: Strip and clean string values across object columns

### 🔍 Intelligent Type Detection
- **Automatic Type Inference**: Converts columns to appropriate data types (numeric, datetime, categorical)
- **Data Integrity**: Only converts when >80% of values can be successfully converted
- **Category Optimization**: Detects and converts low-cardinality columns to categorical type
- **Safe Conversion**: Preserves original data structure on partial conversion failures

### 📊 Advanced Analysis & Reporting
- **Comprehensive Statistics**: 
  - Summary statistics for numeric columns (sum, mean, min, max)
  - Unique value counts for categorical columns
  - Missing value analysis with percentages
  - Data type overview
- **Formatted Reports**: Professional, readable output with organized sections
- **Data Visualization**: Column type distribution charts

### 📁 File Management
- **Multi-file Upload**: Upload and merge multiple CSV/Excel files simultaneously
- **Schema Validation**: Detects and warns about column mismatches during merge
- **Encoding Support**: Automatic fallback to latin-1 encoding for CSV files with UTF-8 issues
- **Format Support**: CSV, XLSX, XLS, and TXT files

## Installation

### Prerequisites
- Python 3.8 or higher
- pip package manager

### Setup

1. **Clone the repository**
```bash
cd /path/to/smartCleaner
```

2. **Create a virtual environment** (recommended)
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

## Usage

### Running the Application

```bash
streamlit run app.py
```

The application will open in your default browser at `http://localhost:8501`

### Android Mobile Version

An Android-ready version of the app is available in the `android/` directory.

- `android/main.py`: Kivy mobile UI entrypoint
- `android/file_handler.py`: filesystem-based file loading and saving
- `android/buildozer.spec`: Android packaging configuration
- `android/README.md`: build and deployment instructions

Run the mobile version locally with:

```bash
python android/main.py
```

Package for Android using Buildozer from the `android/` folder.

### Workflow

1. **Upload Data**
   - Click on "Upload Your Data" section
   - Select one or multiple CSV/Excel files
   - App will validate file sizes (max 50MB total)

2. **Preview Data**
   - View initial statistics (rows, columns, missing values, duplicates)
   - See first 10 rows of your data

3. **Process Data**
   - **Smart Clean**: Remove duplicates, standardize columns, handle missing values
   - **Detect Data Types**: Auto-convert to appropriate data types
   - **Generate Report**: Create comprehensive analysis report

4. **Download Results**
   - Download processed data as CSV
   - Use the report for further analysis

## Project Structure

```
smartCleaner/
├── app.py                 # Main Streamlit application
├── requirements.txt       # Python dependencies
├── README.md             # This file
├── .gitignore           # Git ignore rules
├── core/
│   ├── cleaner.py       # Data cleaning functions
│   ├── transformer.py   # Type detection and conversion
│   └── analyzer.py      # Analysis and reporting
├── utils/
│   └── file_handler.py  # File loading and merging utilities
└── outputs/             # Directory for exported files
```

## API Reference

### core/cleaner.py
```python
smart_clean(df, handle_missing='drop_rows')
```
Cleans and standardizes DataFrame with configurable missing value handling.

### core/transformer.py
```python
detect_types(df)
```
Intelligently converts DataFrame columns to appropriate data types.

### core/analyzer.py
```python
generate_summary(df)
create_report(summary)
```
Generates comprehensive statistics and formatted reports.

### utils/file_handler.py
```python
load_file(uploaded_file)
merge_files(files)
```
Handles file loading and multi-file merging with validation.

## Configuration

Edit the constants at the top of `app.py` to customize:
- `APP_TITLE`: Application name
- `MAX_FILE_SIZE_MB`: Maximum total upload size

## Advanced Features

### Custom Data Cleaning
Modify `core/cleaner.py` to add custom cleaning rules:
```python
def smart_clean(df, handle_missing='drop_rows'):
    # Add your custom cleaning logic here
```

### Type Detection Tuning
Adjust conversion thresholds in `core/transformer.py`:
```python
if (converted_non_null / non_null) > 0.8:  # Change threshold
```

## Error Handling

The application includes comprehensive error handling for:
- File format validation
- Encoding issues
- Schema mismatches during merging
- Data type conversion failures
- Missing value edge cases

All errors are displayed as user-friendly messages in the Streamlit UI.

## Performance Considerations

- **File Size Limits**: Default 50MB per upload to prevent memory issues
- **Caching**: Uses Streamlit's `@st.cache_data` for efficient re-runs
- **Large Datasets**: For files >100MB, consider using Dask or chunked reading

## Future Enhancements

- [ ] Support for Parquet and JSON formats
- [ ] Undo/Redo functionality
- [ ] Batch processing of multiple files
- [ ] Custom regex-based cleaning rules
- [ ] Data profiling and quality scores
- [ ] Export to multiple formats (PDF, Excel reports)
- [ ] Advanced visualizations with Plotly
- [ ] Multi-language support
- [ ] Data validation rules engine
- [ ] API endpoint for programmatic access

## Troubleshooting

**Issue: "No such file or directory" error**
- Ensure you're running the app from the project root directory
- Check that all module files exist in `core/` and `utils/` directories

**Issue: CSV encoding errors**
- The app automatically tries UTF-8 and latin-1 encoding
- If issues persist, convert your file to UTF-8 first

**Issue: Memory errors on large files**
- Reduce file size or increase available system memory
- Use the `MAX_FILE_SIZE_MB` setting to enforce limits

**Issue: Type detection not working as expected**
- Check that >80% of column values are valid for the target type
- Review the columns showing unexpected types

## Contributing

To contribute improvements:
1. Test changes locally with `streamlit run app.py`
2. Ensure all functions have docstrings
3. Follow PEP 8 style guidelines
4. Add type hints to function signatures

## License

MIT License - Feel free to use and modify as needed

## Support

For issues, questions, or suggestions, please review the code comments and docstrings for detailed information on each function.
