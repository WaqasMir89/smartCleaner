"""Application configuration and constants."""

# Application Metadata
APP_TITLE = "Smart Data Cleaner Pro"
APP_ICON = "🚀"
APP_VERSION = "1.1.0"
APP_DESCRIPTION = "Intelligent data cleaning and analysis tool"

# File Upload Settings
MAX_FILE_SIZE_MB = 50
SUPPORTED_EXTENSIONS = ['csv', 'xlsx', 'xls', 'txt']
ENCODING_FALLBACKS = ['utf-8', 'latin-1', 'iso-8859-1']

# Data Cleaning Defaults
DEFAULT_MISSING_STRATEGY = 'drop_rows'
MISSING_THRESHOLD_PCT = 50  # For 'drop_cols' strategy

# Type Detection Settings
NUMERIC_CONVERSION_THRESHOLD = 0.8  # % of values that must convert successfully
DATETIME_CONVERSION_THRESHOLD = 0.8
CATEGORICAL_UNIQUENESS_THRESHOLD = 0.05  # % of unique values
CATEGORICAL_MAX_UNIQUES = 50  # Max unique values to be considered categorical

# UI Settings
PREVIEW_ROWS = 10
CHART_HEIGHT = 400

# Analysis Settings
REPORT_WIDTH = 50  # Characters for report formatting
STATS_DECIMAL_PLACES = 2
