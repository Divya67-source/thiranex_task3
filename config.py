"""
Configuration settings for EDA Project
"""

# Dataset configuration
DATASET_SIZE = 1000
RANDOM_SEED = 42

# Output paths
DATA_PATH = './data/'
OUTPUT_PATH = './outputs/'
VISUALIZATION_PATH = './visualizations/'

# Dataset names
RAW_DATASET_NAME = 'raw_dataset.csv'
CLEANED_DATASET_NAME = 'cleaned_dataset.csv'

# Report names
REPORT_NAME = 'eda_report.txt'
SUMMARY_NAME = 'summary_insights.txt'

# Visualization settings
FIGURE_SIZE = (12, 8)
HEATMAP_SIZE = (14, 10)
PAIR_PLOT_SIZE = (15, 15)
DPI = 300
STYLE = 'whitegrid'

# Statistical thresholds
OUTLIER_IQR_MULTIPLIER = 1.5
Z_SCORE_THRESHOLD = 3.0
CORRELATION_THRESHOLD = 0.7
MISSING_VALUE_THRESHOLD = 0.3  # 30%

# Display settings
MAX_DISPLAY_COLUMNS = 30
MAX_DISPLAY_ROWS = 5
