"""
EDA Project - Quick Demo & Test Script
Demonstrates how to use individual modules
"""

import sys
import os

# Add project directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from data_generation import generate_synthetic_dataset
from data_inspection import inspect_dataset, detect_outliers
from data_cleaning import clean_dataset
from statistical_analysis import compute_statistical_summary, compute_correlations
import pandas as pd

def demo():
    """
    Quick demonstration of EDA project functionality.
    """
    
    print("\n" + "=" * 70)
    print("EDA PROJECT - QUICK DEMO")
    print("=" * 70)
    
    # 1. Generate data
    print("\n[1] GENERATING SYNTHETIC DATA...")
    try:
        df_raw = generate_synthetic_dataset()
        print("✓ Data generated successfully")
    except Exception as e:
        print(f"✗ Error: {e}")
        return
    
    # 2. Inspect data
    print("\n[2] INSPECTING DATA...")
    try:
        inspection_report = inspect_dataset(df_raw)
        print("✓ Data inspection completed")
    except Exception as e:
        print(f"✗ Error: {e}")
        return
    
    # 3. Detect outliers
    print("\n[3] DETECTING OUTLIERS...")
    try:
        outliers = detect_outliers(df_raw, method='iqr')
        print("✓ Outlier detection completed")
    except Exception as e:
        print(f"✗ Error: {e}")
        return
    
    # 4. Clean data
    print("\n[4] CLEANING DATA...")
    try:
        df_cleaned = clean_dataset(df_raw)
        print("✓ Data cleaning completed")
    except Exception as e:
        print(f"✗ Error: {e}")
        return
    
    # 5. Statistical analysis
    print("\n[5] COMPUTING STATISTICS...")
    try:
        stats = compute_statistical_summary(df_cleaned)
        print("✓ Statistical analysis completed")
    except Exception as e:
        print(f"✗ Error: {e}")
        return
    
    # 6. Correlation analysis
    print("\n[6] ANALYZING CORRELATIONS...")
    try:
        corr_matrix, strong_corr = compute_correlations(df_cleaned)
        print("✓ Correlation analysis completed")
    except Exception as e:
        print(f"✗ Error: {e}")
        return
    
    # Print summary
    print("\n" + "=" * 70)
    print("DEMO COMPLETE - KEY FINDINGS")
    print("=" * 70)
    
    print(f"\n✓ Raw Data Shape: {df_raw.shape}")
    print(f"✓ Cleaned Data Shape: {df_cleaned.shape}")
    print(f"✓ Strong Correlations Found: {len(strong_corr)}")
    if strong_corr:
        for col1, col2, corr in strong_corr[:3]:
            print(f"  • {col1} <-> {col2}: {corr:.4f}")
    
    print(f"\n✓ Average Final Grade: {df_cleaned['final_grade'].mean():.2f}/100")
    print(f"✓ Median Attendance: {df_cleaned['attendance_rate'].median():.1f}%")
    
    print("\n" + "=" * 70)
    print("TO RUN FULL ANALYSIS: python main.py")
    print("=" * 70 + "\n")

if __name__ == "__main__":
    demo()
