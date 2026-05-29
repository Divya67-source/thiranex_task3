"""
Data Cleaning Module
Performs data preprocessing and cleaning
"""

import pandas as pd
import numpy as np
from config import DATA_PATH, CLEANED_DATASET_NAME
import os


def clean_dataset(df):
    """
    Perform comprehensive data cleaning.
    
    Args:
        df (pd.DataFrame): Input dataframe
        
    Returns:
        pd.DataFrame: Cleaned dataframe
    """
    
    print("\n" + "=" * 70)
    print("DATA CLEANING & PREPROCESSING")
    print("=" * 70)
    
    df_cleaned = df.copy()
    
    # 1. Remove duplicates
    print("\n1. REMOVING DUPLICATES")
    initial_rows = len(df_cleaned)
    df_cleaned = df_cleaned.drop_duplicates()
    removed_duplicates = initial_rows - len(df_cleaned)
    print(f"   ✓ Removed {removed_duplicates} duplicate rows")
    
    # 2. Handle missing values
    print("\n2. HANDLING MISSING VALUES")
    missing_before = df_cleaned.isnull().sum().sum()
    
    if missing_before > 0:
        print(f"   Total missing values before: {missing_before}")
        
        # For numerical columns: fill with median
        numerical_cols = df_cleaned.select_dtypes(include=[np.number]).columns
        for col in numerical_cols:
            if df_cleaned[col].isnull().sum() > 0:
                median_val = df_cleaned[col].median()
                df_cleaned[col] = df_cleaned[col].fillna(median_val)
                print(f"   ✓ Filled {col} with median: {median_val:.2f}")
        
        # For categorical columns: fill with mode
        categorical_cols = df_cleaned.select_dtypes(include=['object']).columns
        for col in categorical_cols:
            if df_cleaned[col].isnull().sum() > 0:
                mode_val = df_cleaned[col].mode()[0]
                df_cleaned[col] = df_cleaned[col].fillna(mode_val)
                print(f"   ✓ Filled {col} with mode: {mode_val}")
        
        missing_after = df_cleaned.isnull().sum().sum()
        print(f"\n   Total missing values after: {missing_after}")
    else:
        print("   ✓ No missing values to handle")
    
    # 3. Correct data types
    print("\n3. CORRECTING DATA TYPES")
    
    # Ensure proper data types (only for columns without NaN)
    data_types_corrected = {
        'gender': 'category',
        'family_income_level': 'category',
        'campus_location': 'category',
    }
    
    for col, dtype in data_types_corrected.items():
        if col in df_cleaned.columns and df_cleaned[col].dtype != dtype:
            df_cleaned[col] = df_cleaned[col].astype(dtype)
            print(f"   ✓ Converted {col} to {dtype}")
    
    # For integer columns, use nullable Int64 type to handle NaN
    int_cols = ['student_id', 'age', 'is_first_generation', 'previous_failures', 'has_scholarship']
    for col in int_cols:
        if col in df_cleaned.columns:
            try:
                df_cleaned[col] = df_cleaned[col].astype('Int64')
                print(f"   ✓ Converted {col} to Int64 (nullable)")
            except:
                pass
    
    # 4. Remove invalid values
    print("\n4. REMOVING/CORRECTING INVALID VALUES")
    
    # Remove rows with age < 18 or > 25
    initial_rows = len(df_cleaned)
    df_cleaned = df_cleaned[(df_cleaned['age'] >= 18) & (df_cleaned['age'] <= 25)]
    print(f"   ✓ Removed {initial_rows - len(df_cleaned)} rows with invalid age")
    
    # Ensure GPA is between 0 and 4
    df_cleaned['gpa'] = df_cleaned['gpa'].clip(0, 4)
    print(f"   ✓ Clipped GPA values to range [0, 4]")
    
    # Ensure attendance is between 0 and 100
    df_cleaned['attendance_rate'] = df_cleaned['attendance_rate'].clip(0, 100)
    print(f"   ✓ Clipped attendance_rate to range [0, 100]")
    
    # Ensure scores are between 0 and 100
    score_cols = ['midterm_score', 'final_score', 'quiz_average', 'project_score']
    for col in score_cols:
        if col in df_cleaned.columns:
            df_cleaned[col] = df_cleaned[col].clip(0, 100)
    print(f"   ✓ Clipped score columns to range [0, 100]")
    
    # 5. Create new features if needed
    print("\n5. CREATING DERIVED FEATURES")
    
    # Create performance category
    def categorize_performance(score):
        if score >= 90:
            return 'Excellent'
        elif score >= 80:
            return 'Very Good'
        elif score >= 70:
            return 'Good'
        elif score >= 60:
            return 'Satisfactory'
        else:
            return 'Needs Improvement'
    
    df_cleaned['performance_category'] = df_cleaned['final_grade'].apply(categorize_performance)
    print(f"   ✓ Created performance_category column")
    
    # Create study intensity category
    def categorize_study_intensity(hours):
        if hours >= 10:
            return 'High'
        elif hours >= 5:
            return 'Medium'
        else:
            return 'Low'
    
    df_cleaned['study_intensity'] = df_cleaned['study_hours_per_week'].apply(categorize_study_intensity)
    print(f"   ✓ Created study_intensity column")
    
    # 6. Final validation
    print("\n6. FINAL VALIDATION")
    print(f"   ✓ Final dataset shape: {df_cleaned.shape}")
    print(f"   ✓ Final missing values: {df_cleaned.isnull().sum().sum()}")
    print(f"   ✓ Final duplicate rows: {df_cleaned.duplicated().sum()}")
    
    # Save cleaned dataset
    os.makedirs(DATA_PATH, exist_ok=True)
    cleaned_file_path = DATA_PATH + CLEANED_DATASET_NAME
    df_cleaned.to_csv(cleaned_file_path, index=False)
    print(f"   ✓ Cleaned dataset saved to: {cleaned_file_path}")
    
    return df_cleaned


def get_cleaning_summary(df_raw, df_cleaned):
    """
    Generate a summary of cleaning operations.
    
    Args:
        df_raw (pd.DataFrame): Original dataframe
        df_cleaned (pd.DataFrame): Cleaned dataframe
        
    Returns:
        dict: Summary of cleaning operations
    """
    
    summary = {
        'rows_removed': len(df_raw) - len(df_cleaned),
        'columns_added': len(df_cleaned.columns) - len(df_raw.columns),
        'missing_values_handled': df_raw.isnull().sum().sum(),
        'duplicates_removed': df_raw.duplicated().sum(),
        'new_columns': list(set(df_cleaned.columns) - set(df_raw.columns))
    }
    
    return summary
