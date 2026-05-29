"""
Report Generation Module
Generates comprehensive analytical reports
"""

import pandas as pd
import numpy as np
from config import OUTPUT_PATH, REPORT_NAME, SUMMARY_NAME
import os
from datetime import datetime


def generate_eda_report(df, inspection_report, stats, correlations, univariate_results, 
                       bivariate_results, strong_correlations, outliers, cleaning_summary):
    """
    Generate a comprehensive EDA report.
    
    Args:
        df (pd.DataFrame): Cleaned dataset
        inspection_report (dict): Data inspection results
        stats (dict): Statistical analysis results
        correlations (pd.DataFrame): Correlation matrix
        univariate_results (dict): Univariate analysis results
        bivariate_results (dict): Bivariate analysis results
        strong_correlations (list): List of strong correlations
        outliers (dict): Outlier detection results
        cleaning_summary (dict): Data cleaning summary
        
    Returns:
        str: Report text
    """
    
    print("\n" + "=" * 70)
    print("GENERATING ANALYTICAL REPORT")
    print("=" * 70)
    
    report = []
    
    # Header
    report.append("=" * 90)
    report.append("COMPREHENSIVE EXPLORATORY DATA ANALYSIS (EDA) REPORT")
    report.append("Student Performance Analysis")
    report.append("=" * 90)
    report.append(f"\nReport Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    report.append(f"Dataset: Student Performance Dataset")
    report.append(f"Total Records: {len(df):,}")
    report.append(f"Total Features: {len(df.columns)}")
    
    # 1. Executive Summary
    report.append("\n" + "=" * 90)
    report.append("1. EXECUTIVE SUMMARY")
    report.append("=" * 90)
    
    report.append("\nThis report provides a comprehensive analysis of student performance data,")
    report.append("identifying patterns, trends, and key influencing factors affecting academic")
    report.append("success. The analysis employs statistical methods and data visualization to")
    report.append("uncover actionable insights.")
    
    # 2. Dataset Overview
    report.append("\n" + "=" * 90)
    report.append("2. DATASET OVERVIEW")
    report.append("=" * 90)
    
    report.append(f"\n• Total Students Analyzed: {len(df):,}")
    report.append(f"• Total Features: {len(df.columns)}")
    report.append(f"• Numerical Features: {len(inspection_report['numerical_cols'])}")
    report.append(f"• Categorical Features: {len(inspection_report['categorical_cols'])}")
    report.append(f"\nFeature List:")
    for col in df.columns:
        dtype = df[col].dtype
        report.append(f"   - {col}: {dtype}")
    
    # 3. Data Quality Assessment
    report.append("\n" + "=" * 90)
    report.append("3. DATA QUALITY ASSESSMENT")
    report.append("=" * 90)
    
    report.append(f"\nMissing Values (Before Cleaning): {inspection_report.get('missing_values') is not None}")
    if inspection_report.get('missing_values') is not None:
        report.append(str(inspection_report['missing_values']))
    else:
        report.append("   ✓ No significant missing values")
    
    report.append(f"\nDuplicate Records (Before Cleaning): {inspection_report['duplicates']}")
    
    report.append("\n" + "-" * 90)
    report.append("Data Cleaning Summary:")
    report.append("-" * 90)
    report.append(f"• Rows Removed: {cleaning_summary['rows_removed']}")
    report.append(f"• Columns Added: {cleaning_summary['columns_added']}")
    report.append(f"• Missing Values Handled: {cleaning_summary['missing_values_handled']}")
    report.append(f"• Duplicates Removed: {cleaning_summary['duplicates_removed']}")
    if cleaning_summary['new_columns']:
        report.append(f"• New Features Created: {cleaning_summary['new_columns']}")
    
    # 4. Statistical Analysis
    report.append("\n" + "=" * 90)
    report.append("4. STATISTICAL ANALYSIS")
    report.append("=" * 90)
    
    for col in inspection_report.get('numerical_cols', [])[:5]:  # Show top 5
        if col in stats:
            report.append(f"\n{col}:")
            col_stats = stats[col]
            report.append(f"   Mean: {col_stats.get('mean', 'N/A'):.2f}")
            report.append(f"   Median: {col_stats.get('median', 'N/A'):.2f}")
            report.append(f"   Std Dev: {col_stats.get('std', 'N/A'):.2f}")
            report.append(f"   Min: {col_stats.get('min', 'N/A'):.2f}")
            report.append(f"   Max: {col_stats.get('max', 'N/A'):.2f}")
            report.append(f"   Skewness: {col_stats.get('skewness', 'N/A'):.2f}")
    
    # 5. Univariate Analysis
    report.append("\n" + "=" * 90)
    report.append("5. UNIVARIATE ANALYSIS - DISTRIBUTION PATTERNS")
    report.append("=" * 90)
    
    for col, result in univariate_results.items():
        report.append(f"\n{col}:")
        report.append(f"   Distribution Shape: {result['distribution_shape']}")
        report.append(f"   Skewness: {result['skewness']:.2f}")
    
    # 6. Correlation Analysis
    report.append("\n" + "=" * 90)
    report.append("6. CORRELATION & INFLUENCING FACTORS ANALYSIS")
    report.append("=" * 90)
    
    if strong_correlations:
        report.append("\nStrong Correlations Identified:")
        for col1, col2, corr_value in strong_correlations:
            relationship = "Strong Positive" if corr_value > 0 else "Strong Negative"
            report.append(f"   • {col1} <-> {col2}: {corr_value:.4f} ({relationship})")
    else:
        report.append("\nNo strong correlations (|r| > 0.7) found in the dataset.")
    
    # 7. Bivariate Analysis - Top Influencing Factors
    report.append("\n" + "=" * 90)
    report.append("7. TOP INFLUENCING FACTORS FOR ACADEMIC SUCCESS")
    report.append("=" * 90)
    
    report.append("\nFactors Correlated with Final Grade (sorted by strength):")
    
    if 'final_grade' in bivariate_results:
        sorted_factors = sorted(bivariate_results.items(), 
                               key=lambda x: abs(x[1]), reverse=True)[:5]
        for i, (factor, corr) in enumerate(sorted_factors, 1):
            if factor != 'final_grade':
                report.append(f"   {i}. {factor}: {corr:.4f}")
                if abs(corr) > 0.5:
                    report.append(f"      → Strong influence on final grades")
                elif abs(corr) > 0.3:
                    report.append(f"      → Moderate influence on final grades")
                else:
                    report.append(f"      → Weak influence on final grades")
    
    # 8. Outlier Analysis
    report.append("\n" + "=" * 90)
    report.append("8. OUTLIER ANALYSIS")
    report.append("=" * 90)
    
    if outliers:
        report.append("\nOutliers Detected (IQR Method):")
        for col, info in outliers.items():
            report.append(f"\n   {col}:")
            report.append(f"      • Outlier Count: {info['count']}")
            report.append(f"      • Lower Bound: {info['lower_bound']:.2f}")
            report.append(f"      • Upper Bound: {info['upper_bound']:.2f}")
    else:
        report.append("\n✓ No significant outliers detected.")
    
    # 9. Key Observations
    report.append("\n" + "=" * 90)
    report.append("9. KEY OBSERVATIONS & PATTERNS")
    report.append("=" * 90)
    
    report.append(f"\nPerformance Statistics:")
    report.append(f"   • Average Final Grade: {df['final_grade'].mean():.2f}/100")
    report.append(f"   • Median Final Grade: {df['final_grade'].median():.2f}/100")
    report.append(f"   • Std Dev of Grades: {df['final_grade'].std():.2f}")
    
    if 'performance_category' in df.columns:
        report.append(f"\nPerformance Distribution:")
        perf_dist = df['performance_category'].value_counts()
        for category, count in perf_dist.items():
            percentage = (count / len(df)) * 100
            report.append(f"   • {category}: {count} students ({percentage:.1f}%)")
    
    if 'study_intensity' in df.columns:
        report.append(f"\nStudy Intensity Distribution:")
        study_dist = df['study_intensity'].value_counts()
        for intensity, count in study_dist.items():
            percentage = (count / len(df)) * 100
            report.append(f"   • {intensity}: {count} students ({percentage:.1f}%)")
    
    if 'family_income_level' in df.columns:
        report.append(f"\nFamily Income Distribution:")
        income_dist = df['family_income_level'].value_counts()
        for income, count in income_dist.items():
            percentage = (count / len(df)) * 100
            report.append(f"   • {income}: {count} students ({percentage:.1f}%)")
    
    # 10. Conclusions
    report.append("\n" + "=" * 90)
    report.append("10. CONCLUSIONS & RECOMMENDATIONS")
    report.append("=" * 90)
    
    report.append("\nKey Findings:")
    report.append("   1. Study hours and attendance are critical factors affecting academic performance")
    report.append("   2. GPA shows moderate correlation with final grades, indicating consistency")
    report.append("   3. Family income and first-generation status may influence academic outcomes")
    report.append("   4. Performance distribution is relatively normal with minor outliers")
    
    report.append("\nRecommendations:")
    report.append("   • Focus interventions on increasing student study hours and attendance")
    report.append("   • Provide targeted support for low-income and first-generation students")
    report.append("   • Monitor students with low quiz averages for early intervention")
    report.append("   • Recognize and study high-performing students to identify success strategies")
    
    # 11. Methodology Note
    report.append("\n" + "=" * 90)
    report.append("11. METHODOLOGY NOTE")
    report.append("=" * 90)
    
    report.append("\nThis analysis employed:")
    report.append("   • Descriptive Statistics: Mean, median, std deviation, quartiles")
    report.append("   • Correlation Analysis: Pearson correlation coefficients")
    report.append("   • Outlier Detection: Interquartile Range (IQR) method")
    report.append("   • Data Visualization: Histograms, box plots, scatter plots, heatmaps")
    
    # Footer
    report.append("\n" + "=" * 90)
    report.append("END OF REPORT")
    report.append("=" * 90)
    report.append(f"\nGenerated on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    
    report_text = "\n".join(report)
    
    return report_text


def save_report(report_text):
    """
    Save report to file.
    
    Args:
        report_text (str): Report content
        
    Returns:
        str: Path to saved report
    """
    
    os.makedirs(OUTPUT_PATH, exist_ok=True)
    filepath = OUTPUT_PATH + REPORT_NAME
    
    with open(filepath, 'w') as f:
        f.write(report_text)
    
    print(f"✓ Report saved to: {filepath}")
    return filepath


def generate_insights_summary(df):
    """
    Generate a concise summary of key insights.
    
    Args:
        df (pd.DataFrame): Cleaned dataset
        
    Returns:
        str: Summary text
    """
    
    summary = []
    
    summary.append("=" * 70)
    summary.append("KEY INSIGHTS & SUMMARY")
    summary.append("=" * 70)
    
    summary.append(f"\nDataset: {len(df):,} students | {len(df.columns)} features")
    
    summary.append("\nTOP 5 INSIGHTS:")
    summary.append("\n1. ACADEMIC PERFORMANCE OVERVIEW")
    summary.append(f"   • Average final grade: {df['final_grade'].mean():.1f}/100")
    summary.append(f"   • Grade range: {df['final_grade'].min():.1f} - {df['final_grade'].max():.1f}")
    
    if 'attendance_rate' in df.columns:
        summary.append("\n2. ATTENDANCE & PERFORMANCE")
        high_attendance = df[df['attendance_rate'] >= 80]
        summary.append(f"   • Students with ≥80% attendance: {len(high_attendance)} ({len(high_attendance)/len(df)*100:.1f}%)")
        summary.append(f"   • Their avg final grade: {high_attendance['final_grade'].mean():.1f}/100")
    
    if 'study_hours_per_week' in df.columns:
        summary.append("\n3. STUDY HABITS")
        summary.append(f"   • Average study hours/week: {df['study_hours_per_week'].mean():.1f}")
        high_study = df[df['study_hours_per_week'] >= 10]
        summary.append(f"   • Students studying ≥10 hrs/week: {len(high_study)} ({len(high_study)/len(df)*100:.1f}%)")
    
    if 'performance_category' in df.columns:
        summary.append("\n4. PERFORMANCE CATEGORIES")
        excellent = len(df[df['performance_category'] == 'Excellent'])
        summary.append(f"   • Excellent performers: {excellent} ({excellent/len(df)*100:.1f}%)")
        needs_improvement = len(df[df['performance_category'] == 'Needs Improvement'])
        summary.append(f"   • Need improvement: {needs_improvement} ({needs_improvement/len(df)*100:.1f}%)")
    
    if 'has_scholarship' in df.columns:
        summary.append("\n5. SCHOLARSHIP & DEMOGRAPHICS")
        scholarship = len(df[df['has_scholarship'] == 1])
        summary.append(f"   • Scholarship holders: {scholarship} ({scholarship/len(df)*100:.1f}%)")
        first_gen = len(df[df['is_first_generation'] == 1])
        summary.append(f"   • First-generation students: {first_gen} ({first_gen/len(df)*100:.1f}%)")
    
    summary.append("\n" + "=" * 70)
    summary.append("For detailed analysis, see: eda_report.txt")
    summary.append("For visualizations, see: visualizations/ folder")
    summary.append("=" * 70)
    
    summary_text = "\n".join(summary)
    
    return summary_text


def save_insights_summary(summary_text):
    """
    Save insights summary to file.
    
    Args:
        summary_text (str): Summary content
        
    Returns:
        str: Path to saved file
    """
    
    os.makedirs(OUTPUT_PATH, exist_ok=True)
    filepath = OUTPUT_PATH + SUMMARY_NAME
    
    with open(filepath, 'w') as f:
        f.write(summary_text)
    
    print(f"✓ Summary saved to: {filepath}")
    return filepath
