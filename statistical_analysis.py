"""
Statistical Analysis Module
Performs statistical summaries and analysis
"""

import pandas as pd
import numpy as np


def compute_statistical_summary(df):
    """
    Compute comprehensive statistical summary.
    
    Args:
        df (pd.DataFrame): Input dataframe
        
    Returns:
        dict: Dictionary containing statistical summaries
    """
    
    print("\n" + "=" * 70)
    print("STATISTICAL ANALYSIS")
    print("=" * 70)
    
    stats = {}
    
    # Numerical columns only
    numerical_cols = df.select_dtypes(include=[np.number]).columns
    
    print("\n1. DESCRIPTIVE STATISTICS")
    print(df[numerical_cols].describe())
    stats['descriptive'] = df[numerical_cols].describe()
    
    print("\n2. ADVANCED STATISTICS")
    print("\n   Column-wise Statistics:")
    
    for col in numerical_cols:
        print(f"\n   {col}:")
        print(f"      Mean: {df[col].mean():.2f}")
        print(f"      Median: {df[col].median():.2f}")
        print(f"      Mode: {df[col].mode().values[0]:.2f}" if len(df[col].mode()) > 0 else "      Mode: No mode")
        print(f"      Std Dev: {df[col].std():.2f}")
        print(f"      Variance: {df[col].var():.2f}")
        print(f"      Skewness: {df[col].skew():.2f}")
        print(f"      Kurtosis: {df[col].kurtosis():.2f}")
        print(f"      Min: {df[col].min():.2f}")
        print(f"      Max: {df[col].max():.2f}")
        print(f"      Range: {df[col].max() - df[col].min():.2f}")
        print(f"      IQR: {df[col].quantile(0.75) - df[col].quantile(0.25):.2f}")
        
        stats[col] = {
            'mean': df[col].mean(),
            'median': df[col].median(),
            'mode': df[col].mode().values[0] if len(df[col].mode()) > 0 else None,
            'std': df[col].std(),
            'variance': df[col].var(),
            'skewness': df[col].skew(),
            'kurtosis': df[col].kurtosis(),
            'min': df[col].min(),
            'max': df[col].max(),
            'range': df[col].max() - df[col].min(),
            'iqr': df[col].quantile(0.75) - df[col].quantile(0.25),
        }
    
    print("\n3. PERCENTILE ANALYSIS")
    percentiles = [10, 25, 50, 75, 90]
    for col in numerical_cols:
        print(f"\n   {col} Percentiles:")
        for p in percentiles:
            value = df[col].quantile(p/100)
            print(f"      {p}th percentile: {value:.2f}")
    
    print("\n4. CATEGORICAL SUMMARY")
    categorical_cols = df.select_dtypes(include=['object', 'category']).columns
    
    for col in categorical_cols:
        print(f"\n   {col}:")
        print(f"      Unique values: {df[col].nunique()}")
        print(f"      Mode: {df[col].mode().values[0]}")
        print(f"      Distribution:")
        print(df[col].value_counts())
        
        stats[col] = {
            'unique_count': df[col].nunique(),
            'mode': df[col].mode().values[0],
            'distribution': df[col].value_counts().to_dict()
        }
    
    return stats


def compute_correlations(df):
    """
    Compute correlation matrix and identify strong correlations.
    
    Args:
        df (pd.DataFrame): Input dataframe
        
    Returns:
        pd.DataFrame: Correlation matrix
    """
    
    from config import CORRELATION_THRESHOLD
    
    print("\n" + "=" * 70)
    print("CORRELATION ANALYSIS")
    print("=" * 70)
    
    numerical_cols = df.select_dtypes(include=[np.number]).columns
    correlation_matrix = df[numerical_cols].corr()
    
    print("\n1. FULL CORRELATION MATRIX")
    print(correlation_matrix)
    
    print("\n2. STRONG CORRELATIONS (|r| > {:.1f})".format(CORRELATION_THRESHOLD))
    
    # Find strong correlations
    strong_correlations = []
    for i in range(len(correlation_matrix.columns)):
        for j in range(i+1, len(correlation_matrix.columns)):
            corr_value = correlation_matrix.iloc[i, j]
            if abs(corr_value) > CORRELATION_THRESHOLD:
                col1 = correlation_matrix.columns[i]
                col2 = correlation_matrix.columns[j]
                strong_correlations.append((col1, col2, corr_value))
                print(f"\n   {col1} <-> {col2}: {corr_value:.4f}")
    
    if not strong_correlations:
        print("\n   No strong correlations found.")
    
    return correlation_matrix, strong_correlations


def compute_univariate_analysis(df):
    """
    Perform univariate analysis for each numerical column.
    
    Args:
        df (pd.DataFrame): Input dataframe
        
    Returns:
        dict: Univariate analysis results
    """
    
    print("\n" + "=" * 70)
    print("UNIVARIATE ANALYSIS")
    print("=" * 70)
    
    numerical_cols = df.select_dtypes(include=[np.number]).columns
    univariate_results = {}
    
    for col in numerical_cols:
        print(f"\n{col}:")
        print(f"   Mean: {df[col].mean():.2f}")
        print(f"   Median: {df[col].median():.2f}")
        print(f"   Std Dev: {df[col].std():.2f}")
        print(f"   Distribution shape: ", end='')
        
        skewness = df[col].skew()
        if abs(skewness) < 0.5:
            dist_shape = "Approximately Symmetric"
        elif skewness > 0:
            dist_shape = "Right-skewed (Positive skew)"
        else:
            dist_shape = "Left-skewed (Negative skew)"
        
        print(dist_shape)
        
        univariate_results[col] = {
            'distribution_shape': dist_shape,
            'skewness': skewness
        }
    
    return univariate_results


def compute_bivariate_analysis(df, target_col='final_grade'):
    """
    Perform bivariate analysis with a target column.
    
    Args:
        df (pd.DataFrame): Input dataframe
        target_col (str): Target column for bivariate analysis
        
    Returns:
        dict: Bivariate analysis results
    """
    
    print("\n" + "=" * 70)
    print("BIVARIATE ANALYSIS")
    print("=" * 70)
    print(f"\nTarget variable: {target_col}")
    
    bivariate_results = {}
    numerical_cols = df.select_dtypes(include=[np.number]).columns
    
    print("\n1. CORRELATION WITH TARGET VARIABLE")
    correlations_with_target = df[numerical_cols].corrwith(df[target_col]).sort_values(ascending=False)
    
    for col, corr in correlations_with_target.items():
        print(f"   {col}: {corr:.4f}")
        bivariate_results[col] = corr
    
    print("\n2. TOP INFLUENCING FACTORS")
    top_factors = correlations_with_target.drop(target_col).abs().nlargest(5)
    for i, (col, corr) in enumerate(top_factors.items(), 1):
        actual_corr = correlations_with_target[col]
        print(f"   {i}. {col}: {actual_corr:.4f}")
    
    return bivariate_results
