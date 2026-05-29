"""
EXPLORATORY DATA ANALYSIS (EDA) PROJECT
========================================

A comprehensive, modular EDA project that:
1. Generates synthetic datasets automatically
2. Performs data inspection and cleaning
3. Conducts statistical analysis
4. Creates detailed visualizations
5. Generates analytical reports

Author: EDA System
Date: 2024
Version: 1.0

Usage:
    python main.py
    
This will execute the complete EDA pipeline and generate:
- Cleaned dataset
- Statistical analysis
- Multiple visualizations
- Comprehensive reports
"""

import pandas as pd
import numpy as np
import sys
import os
from datetime import datetime

# Import custom modules
from config import *
from data_generation import generate_synthetic_dataset
from data_inspection import inspect_dataset, detect_outliers
from data_cleaning import clean_dataset, get_cleaning_summary
from statistical_analysis import (compute_statistical_summary, compute_correlations,
                                   compute_univariate_analysis, compute_bivariate_analysis)
from visualization import create_all_visualizations
from report_generation import (generate_eda_report, save_report,
                               generate_insights_summary, save_insights_summary)


def print_banner():
    """Print project banner."""
    
    print("\n" + "=" * 70)
    print("╔" + "=" * 68 + "╗")
    print("║" + " " * 68 + "║")
    print("║" + "  EXPLORATORY DATA ANALYSIS (EDA) PROJECT".center(68) + "║")
    print("║" + "  Comprehensive Data Analysis & Visualization Framework".center(68) + "║")
    print("║" + " " * 68 + "║")
    print("╚" + "=" * 68 + "╝")
    print("=" * 70)
    print(f"\nExecution Started: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")


def print_section(title):
    """Print section header."""
    print(f"\n{'=' * 70}")
    print(f"► {title}")
    print(f"{'=' * 70}")


def main():
    """
    Main execution function orchestrating the complete EDA pipeline.
    """
    
    print_banner()
    
    try:
        # =====================================================================
        # STEP 1: GENERATE SYNTHETIC DATASET
        # =====================================================================
        print_section("STEP 1: DATA GENERATION")
        
        df_raw = generate_synthetic_dataset()
        print(f"\n✓ Synthetic dataset generated with {df_raw.shape[0]} rows and {df_raw.shape[1]} columns")
        
        # =====================================================================
        # STEP 2: DATA INSPECTION
        # =====================================================================
        print_section("STEP 2: DATA INSPECTION & EXPLORATION")
        
        inspection_report = inspect_dataset(df_raw)
        print("\n✓ Data inspection completed")
        
        # =====================================================================
        # STEP 3: OUTLIER DETECTION
        # =====================================================================
        print_section("STEP 3: OUTLIER DETECTION")
        
        outliers = detect_outliers(df_raw, method='iqr')
        print("\n✓ Outlier detection completed")
        
        # =====================================================================
        # STEP 4: DATA CLEANING
        # =====================================================================
        print_section("STEP 4: DATA CLEANING & PREPROCESSING")
        
        df_cleaned = clean_dataset(df_raw)
        cleaning_summary = get_cleaning_summary(df_raw, df_cleaned)
        print("\n✓ Data cleaning completed")
        
        # =====================================================================
        # STEP 5: STATISTICAL ANALYSIS
        # =====================================================================
        print_section("STEP 5: STATISTICAL ANALYSIS")
        
        stats = compute_statistical_summary(df_cleaned)
        print("\n✓ Statistical analysis completed")
        
        # =====================================================================
        # STEP 6: CORRELATION ANALYSIS
        # =====================================================================
        print_section("STEP 6: CORRELATION & RELATIONSHIP ANALYSIS")
        
        correlation_matrix, strong_correlations = compute_correlations(df_cleaned)
        print("\n✓ Correlation analysis completed")
        
        # =====================================================================
        # STEP 7: UNIVARIATE ANALYSIS
        # =====================================================================
        print_section("STEP 7: UNIVARIATE ANALYSIS")
        
        univariate_results = compute_univariate_analysis(df_cleaned)
        print("\n✓ Univariate analysis completed")
        
        # =====================================================================
        # STEP 8: BIVARIATE ANALYSIS
        # =====================================================================
        print_section("STEP 8: BIVARIATE ANALYSIS - INFLUENCING FACTORS")
        
        bivariate_results = compute_bivariate_analysis(df_cleaned, target_col='final_grade')
        print("\n✓ Bivariate analysis completed")
        
        # =====================================================================
        # STEP 9: VISUALIZATIONS
        # =====================================================================
        print_section("STEP 9: CREATING VISUALIZATIONS")
        
        create_all_visualizations(df_cleaned)
        print("\n✓ All visualizations created successfully")
        
        # =====================================================================
        # STEP 10: REPORT GENERATION
        # =====================================================================
        print_section("STEP 10: GENERATING REPORTS")
        
        report_text = generate_eda_report(
            df_cleaned,
            inspection_report,
            stats,
            correlation_matrix,
            univariate_results,
            bivariate_results,
            strong_correlations,
            outliers,
            cleaning_summary
        )
        
        report_path = save_report(report_text)
        
        # Print report preview
        print("\n" + report_text[:2000] + "\n...[Report continues]...")
        
        # Generate and save insights summary
        insights_summary = generate_insights_summary(df_cleaned)
        insights_path = save_insights_summary(insights_summary)
        
        print("\n" + insights_summary)
        
        # =====================================================================
        # STEP 11: FINAL SUMMARY
        # =====================================================================
        print_section("ANALYSIS COMPLETE - SUMMARY")
        
        print("\n📊 OUTPUT FILES GENERATED:")
        print(f"\n   Data Files:")
        print(f"   ✓ Raw Dataset: {DATA_PATH}{RAW_DATASET_NAME}")
        print(f"   ✓ Cleaned Dataset: {DATA_PATH}{CLEANED_DATASET_NAME}")
        
        print(f"\n   Reports:")
        print(f"   ✓ Full Report: {report_path}")
        print(f"   ✓ Insights Summary: {insights_path}")
        
        print(f"\n   Visualizations (12 files):")
        viz_files = [
            "01_distributions_histograms.png",
            "02_boxplots.png",
            "03_violin_plots.png",
            "04_categorical_bar_plots.png",
            "05_correlation_heatmap.png",
            "06_scatter_plots.png",
            "07_line_plots_trends.png",
            "08_pie_charts.png",
            "09_count_plots.png",
            "10_pair_plot.png",
            "11_performance_analysis.png",
            "12_summary_dashboard.png"
        ]
        
        for viz_file in viz_files:
            print(f"   ✓ {VISUALIZATION_PATH}{viz_file}")
        
        print("\n" + "=" * 70)
        print("📈 ANALYSIS STATISTICS")
        print("=" * 70)
        
        print(f"\nDataset Statistics:")
        print(f"   • Total Records: {len(df_cleaned):,}")
        print(f"   • Total Features: {len(df_cleaned.columns)}")
        print(f"   • Numerical Features: {len(df_cleaned.select_dtypes(include=[np.number]).columns)}")
        print(f"   • Categorical Features: {len(df_cleaned.select_dtypes(include=['object', 'category']).columns)}")
        print(f"   • Missing Values (after cleaning): {df_cleaned.isnull().sum().sum()}")
        print(f"   • Duplicate Records (after cleaning): {df_cleaned.duplicated().sum()}")
        
        print(f"\nData Quality Metrics:")
        print(f"   • Rows Removed: {cleaning_summary['rows_removed']}")
        print(f"   • Columns Added: {cleaning_summary['columns_added']}")
        print(f"   • Data Completeness: {(1 - df_cleaned.isnull().sum().sum() / (len(df_cleaned) * len(df_cleaned.columns))) * 100:.2f}%")
        
        print(f"\nAnalysis Summary:")
        print(f"   • Strong Correlations Found: {len(strong_correlations)}")
        print(f"   • Outliers Detected: {sum(outlier['count'] for outlier in outliers.values())}")
        print(f"   • Visualizations Generated: 12")
        print(f"   • Reports Generated: 2")
        
        print("\n" + "=" * 70)
        print("✅ EDA PROJECT COMPLETED SUCCESSFULLY!")
        print("=" * 70)
        print(f"\nExecution Finished: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        print("\n" + "=" * 70)
        
        return 0
    
    except Exception as e:
        print("\n" + "=" * 70)
        print("❌ ERROR ENCOUNTERED")
        print("=" * 70)
        print(f"\nError Details: {str(e)}")
        print(f"\nError Type: {type(e).__name__}")
        import traceback
        print("\nFull Traceback:")
        print(traceback.format_exc())
        
        return 1


if __name__ == "__main__":
    """
    Entry point for the EDA project.
    
    Ensures all required directories exist before execution.
    """
    
    # Create necessary directories
    for directory in [DATA_PATH, OUTPUT_PATH, VISUALIZATION_PATH]:
        os.makedirs(directory, exist_ok=True)
    
    # Run main pipeline
    exit_code = main()
    
    # Exit with appropriate code
    sys.exit(exit_code)
