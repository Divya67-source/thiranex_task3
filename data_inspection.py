"""
Data Inspection Module
Performs detailed data inspection and exploration
"""

import pandas as pd
import numpy as np
from config import MAX_DISPLAY_ROWS


def inspect_dataset(df):
    """
    Perform comprehensive data inspection.
    
    Args:
        df (pd.DataFrame): Input dataframe
        
    Returns:
        dict: Dictionary containing inspection results
    """
    
    print("\n" + "=" * 70)
    print("DATA INSPECTION")
    print("=" * 70)
    
    inspection_report = {}
    
    # 1. Dataset Shape
    print(f"\n1. DATASET SHAPE")
    print(f"   - Rows: {df.shape[0]}")
    print(f"   - Columns: {df.shape[1]}")
    inspection_report['shape'] = df.shape
    
    # 2. Column Information
    print(f"\n2. COLUMN INFORMATION")
    print(f"   Columns: {list(df.columns)}")
    print(f"\n   Data Types:")
    print(df.dtypes)
    inspection_report['data_types'] = df.dtypes
    
    # 3. First and Last Rows
    print(f"\n3. FIRST 5 ROWS")
    print(df.head(MAX_DISPLAY_ROWS))
    
    print(f"\n4. LAST 5 ROWS")
    print(df.tail(MAX_DISPLAY_ROWS))
    
    # 5. Missing Values Analysis
    print(f"\n5. MISSING VALUES ANALYSIS")
    missing_count = df.isnull().sum()
    missing_percentage = (missing_count / len(df)) * 100
    
    missing_df = pd.DataFrame({
        'Missing_Count': missing_count,
        'Missing_Percentage': missing_percentage
    })
    missing_df = missing_df[missing_df['Missing_Count'] > 0]
    
    if len(missing_df) > 0:
        print(missing_df)
        inspection_report['missing_values'] = missing_df
    else:
        print("   ✓ No missing values found!")
        inspection_report['missing_values'] = None
    
    # 6. Duplicate Records
    print(f"\n6. DUPLICATE RECORDS")
    duplicate_count = df.duplicated().sum()
    print(f"   - Total duplicates: {duplicate_count}")
    if duplicate_count > 0:
        print(f"   - Duplicate percentage: {(duplicate_count/len(df)*100):.2f}%")
    inspection_report['duplicates'] = duplicate_count
    
    # 7. Unique Value Counts
    print(f"\n7. UNIQUE VALUE COUNTS")
    for col in df.columns:
        unique_count = df[col].nunique()
        print(f"   - {col}: {unique_count} unique values")
    inspection_report['unique_counts'] = df.nunique()
    
    # 8. Categorical Columns Summary
    print(f"\n8. CATEGORICAL COLUMNS SUMMARY")
    categorical_cols = df.select_dtypes(include=['object']).columns.tolist()
    if categorical_cols:
        for col in categorical_cols:
            print(f"\n   {col}:")
            print(f"   {df[col].value_counts()}")
    else:
        print("   No categorical columns found!")
    inspection_report['categorical_cols'] = categorical_cols
    
    # 9. Numerical Columns Summary
    print(f"\n9. NUMERICAL COLUMNS SUMMARY")
    numerical_cols = df.select_dtypes(include=[np.number]).columns.tolist()
    print(f"\n   Basic Statistics:")
    print(df[numerical_cols].describe())
    inspection_report['numerical_cols'] = numerical_cols
    
    # 10. Data Type Summary
    print(f"\n10. DATA TYPE SUMMARY")
    print(df.info())
    
    return inspection_report


def detect_outliers(df, method='iqr'):
    """
    Detect outliers in numerical columns.
    
    Args:
        df (pd.DataFrame): Input dataframe
        method (str): 'iqr' or 'zscore'
        
    Returns:
        dict: Dictionary containing outlier information
    """
    
    from config import OUTLIER_IQR_MULTIPLIER, Z_SCORE_THRESHOLD
    
    print("\n" + "=" * 70)
    print("OUTLIER DETECTION")
    print("=" * 70)
    
    outliers = {}
    numerical_cols = df.select_dtypes(include=[np.number]).columns
    
    if method == 'iqr':
        print("\nUsing IQR Method:")
        for col in numerical_cols:
            Q1 = df[col].quantile(0.25)
            Q3 = df[col].quantile(0.75)
            IQR = Q3 - Q1
            
            lower_bound = Q1 - OUTLIER_IQR_MULTIPLIER * IQR
            upper_bound = Q3 + OUTLIER_IQR_MULTIPLIER * IQR
            
            outlier_mask = (df[col] < lower_bound) | (df[col] > upper_bound)
            outlier_count = outlier_mask.sum()
            
            if outlier_count > 0:
                print(f"\n   {col}:")
                print(f"      - Outliers found: {outlier_count}")
                print(f"      - Lower bound: {lower_bound:.2f}")
                print(f"      - Upper bound: {upper_bound:.2f}")
                outliers[col] = {
                    'count': outlier_count,
                    'lower_bound': lower_bound,
                    'upper_bound': upper_bound
                }
    
    return outliers
