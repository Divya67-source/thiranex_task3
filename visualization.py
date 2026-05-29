"""
Visualization Module
Creates comprehensive visualizations for EDA
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from config import FIGURE_SIZE, HEATMAP_SIZE, DPI, STYLE, VISUALIZATION_PATH
import os


def setup_plotting_style():
    """Set up matplotlib and seaborn styling."""
    
    sns.set_style(STYLE)
    plt.rcParams['figure.figsize'] = FIGURE_SIZE
    plt.rcParams['font.size'] = 10
    plt.rcParams['axes.labelsize'] = 11
    plt.rcParams['axes.titlesize'] = 13
    plt.rcParams['xtick.labelsize'] = 9
    plt.rcParams['ytick.labelsize'] = 9
    plt.rcParams['legend.fontsize'] = 10


def save_figure(filename):
    """
    Save current figure to file.
    
    Args:
        filename (str): Name of the file to save
    """
    
    os.makedirs(VISUALIZATION_PATH, exist_ok=True)
    filepath = VISUALIZATION_PATH + filename
    plt.savefig(filepath, dpi=DPI, bbox_inches='tight')
    print(f"   ✓ Saved: {filepath}")
    plt.close()


def create_distributions(df):
    """
    Create histograms for numerical columns.
    
    Args:
        df (pd.DataFrame): Input dataframe
    """
    
    print("\n" + "=" * 70)
    print("CREATING VISUALIZATIONS - DISTRIBUTIONS")
    print("=" * 70)
    
    numerical_cols = df.select_dtypes(include=[np.number]).columns
    
    # Distribution overview
    n_cols = 3
    n_rows = (len(numerical_cols) + n_cols - 1) // n_cols
    
    fig, axes = plt.subplots(n_rows, n_cols, figsize=(18, 5*n_rows))
    axes = axes.flatten() if len(numerical_cols) > 1 else [axes]
    
    for idx, col in enumerate(numerical_cols):
        axes[idx].hist(df[col], bins=30, color='skyblue', edgecolor='black', alpha=0.7)
        axes[idx].set_title(f'Distribution of {col}', fontweight='bold')
        axes[idx].set_xlabel(col)
        axes[idx].set_ylabel('Frequency')
        axes[idx].grid(axis='y', alpha=0.3)
    
    # Remove empty subplots
    for idx in range(len(numerical_cols), len(axes)):
        fig.delaxes(axes[idx])
    
    plt.tight_layout()
    save_figure('01_distributions_histograms.png')
    print("✓ Distributions (histograms) created")


def create_boxplots(df):
    """
    Create box plots for numerical columns.
    
    Args:
        df (pd.DataFrame): Input dataframe
    """
    
    print("✓ Creating box plots...")
    
    numerical_cols = df.select_dtypes(include=[np.number]).columns
    n_cols = 3
    n_rows = (len(numerical_cols) + n_cols - 1) // n_cols
    
    fig, axes = plt.subplots(n_rows, n_cols, figsize=(18, 5*n_rows))
    axes = axes.flatten() if len(numerical_cols) > 1 else [axes]
    
    for idx, col in enumerate(numerical_cols):
        axes[idx].boxplot(df[col], vert=True)
        axes[idx].set_title(f'Box Plot of {col}', fontweight='bold')
        axes[idx].set_ylabel(col)
        axes[idx].grid(axis='y', alpha=0.3)
    
    for idx in range(len(numerical_cols), len(axes)):
        fig.delaxes(axes[idx])
    
    plt.tight_layout()
    save_figure('02_boxplots.png')


def create_violinplots(df):
    """
    Create violin plots for numerical columns.
    
    Args:
        df (pd.DataFrame): Input dataframe
    """
    
    print("✓ Creating violin plots...")
    
    numerical_cols = df.select_dtypes(include=[np.number]).columns
    n_cols = 3
    n_rows = (len(numerical_cols) + n_cols - 1) // n_cols
    
    fig, axes = plt.subplots(n_rows, n_cols, figsize=(18, 5*n_rows))
    axes = axes.flatten() if len(numerical_cols) > 1 else [axes]
    
    for idx, col in enumerate(numerical_cols):
        data_to_plot = df[col].dropna()
        parts = axes[idx].violinplot([data_to_plot], positions=[0], widths=0.7, showmeans=True)
        axes[idx].set_title(f'Violin Plot of {col}', fontweight='bold')
        axes[idx].set_ylabel(col)
        axes[idx].set_xticks([])
        axes[idx].grid(axis='y', alpha=0.3)
    
    for idx in range(len(numerical_cols), len(axes)):
        fig.delaxes(axes[idx])
    
    plt.tight_layout()
    save_figure('03_violin_plots.png')


def create_categorical_plots(df):
    """
    Create bar plots for categorical columns.
    
    Args:
        df (pd.DataFrame): Input dataframe
    """
    
    print("✓ Creating categorical bar plots...")
    
    categorical_cols = df.select_dtypes(include=['object', 'category']).columns
    
    if len(categorical_cols) == 0:
        return
    
    n_cols = 2
    n_rows = (len(categorical_cols) + n_cols - 1) // n_cols
    
    fig, axes = plt.subplots(n_rows, n_cols, figsize=(15, 5*n_rows))
    axes = axes.flatten() if len(categorical_cols) > 1 else [axes]
    
    for idx, col in enumerate(categorical_cols):
        df[col].value_counts().plot(kind='bar', ax=axes[idx], color='teal', alpha=0.7, edgecolor='black')
        axes[idx].set_title(f'Distribution of {col}', fontweight='bold')
        axes[idx].set_xlabel(col)
        axes[idx].set_ylabel('Count')
        axes[idx].grid(axis='y', alpha=0.3)
        plt.setp(axes[idx].xaxis.get_majorticklabels(), rotation=45, ha='right')
    
    for idx in range(len(categorical_cols), len(axes)):
        fig.delaxes(axes[idx])
    
    plt.tight_layout()
    save_figure('04_categorical_bar_plots.png')


def create_correlation_heatmap(df):
    """
    Create correlation heatmap for numerical columns.
    
    Args:
        df (pd.DataFrame): Input dataframe
    """
    
    print("✓ Creating correlation heatmap...")
    
    numerical_cols = df.select_dtypes(include=[np.number]).columns
    correlation_matrix = df[numerical_cols].corr()
    
    fig, ax = plt.subplots(figsize=HEATMAP_SIZE)
    sns.heatmap(correlation_matrix, annot=True, fmt='.2f', cmap='coolwarm', 
                center=0, square=True, ax=ax, cbar_kws={'label': 'Correlation'})
    ax.set_title('Correlation Matrix Heatmap', fontweight='bold', fontsize=16)
    plt.tight_layout()
    save_figure('05_correlation_heatmap.png')


def create_scatter_plots(df):
    """
    Create scatter plots for key relationships.
    
    Args:
        df (pd.DataFrame): Input dataframe
    """
    
    print("✓ Creating scatter plots...")
    
    numerical_cols = df.select_dtypes(include=[np.number]).columns
    
    if len(numerical_cols) < 2:
        return
    
    # Key relationships to plot
    key_pairs = [
        ('study_hours_per_week', 'final_grade'),
        ('attendance_rate', 'final_grade'),
        ('gpa', 'final_grade'),
        ('quiz_average', 'final_score'),
    ]
    
    existing_pairs = [(col1, col2) for col1, col2 in key_pairs if col1 in df.columns and col2 in df.columns]
    
    if not existing_pairs:
        return
    
    n_cols = 2
    n_rows = (len(existing_pairs) + n_cols - 1) // n_cols
    
    fig, axes = plt.subplots(n_rows, n_cols, figsize=(15, 5*n_rows))
    axes = axes.flatten() if len(existing_pairs) > 1 else [axes]
    
    for idx, (col1, col2) in enumerate(existing_pairs):
        axes[idx].scatter(df[col1], df[col2], alpha=0.6, color='purple', edgecolor='black', s=50)
        axes[idx].set_xlabel(col1, fontweight='bold')
        axes[idx].set_ylabel(col2, fontweight='bold')
        axes[idx].set_title(f'{col1} vs {col2}', fontweight='bold')
        axes[idx].grid(alpha=0.3)
    
    for idx in range(len(existing_pairs), len(axes)):
        fig.delaxes(axes[idx])
    
    plt.tight_layout()
    save_figure('06_scatter_plots.png')


def create_line_plots(df):
    """
    Create line plots for trends.
    
    Args:
        df (pd.DataFrame): Input dataframe
    """
    
    print("✓ Creating line plots...")
    
    numerical_cols = df.select_dtypes(include=[np.number]).columns
    
    if len(numerical_cols) < 2:
        return
    
    fig, ax = plt.subplots(figsize=FIGURE_SIZE)
    
    # Plot cumulative trends
    sample_cols = list(numerical_cols)[:5]
    
    for col in sample_cols:
        sorted_vals = df[col].sort_values().reset_index(drop=True)
        ax.plot(sorted_vals.index, sorted_vals.values, marker='o', label=col, linewidth=2, markersize=3, alpha=0.7)
    
    ax.set_xlabel('Index (sorted)', fontweight='bold')
    ax.set_ylabel('Value', fontweight='bold')
    ax.set_title('Trends in Key Numerical Variables', fontweight='bold', fontsize=14)
    ax.legend(loc='best')
    ax.grid(alpha=0.3)
    
    plt.tight_layout()
    save_figure('07_line_plots_trends.png')


def create_pie_charts(df):
    """
    Create pie charts for categorical distributions.
    
    Args:
        df (pd.DataFrame): Input dataframe
    """
    
    print("✓ Creating pie charts...")
    
    categorical_cols = df.select_dtypes(include=['object', 'category']).columns
    
    if len(categorical_cols) == 0:
        return
    
    n_cols = 2
    n_rows = (len(categorical_cols) + n_cols - 1) // n_cols
    
    fig, axes = plt.subplots(n_rows, n_cols, figsize=(15, 6*n_rows))
    axes = axes.flatten() if len(categorical_cols) > 1 else [axes]
    
    for idx, col in enumerate(categorical_cols):
        value_counts = df[col].value_counts()
        colors = plt.cm.Set3(np.linspace(0, 1, len(value_counts)))
        axes[idx].pie(value_counts.values, labels=value_counts.index, autopct='%1.1f%%',
                     startangle=90, colors=colors, textprops={'fontsize': 10})
        axes[idx].set_title(f'Distribution of {col}', fontweight='bold')
    
    for idx in range(len(categorical_cols), len(axes)):
        fig.delaxes(axes[idx])
    
    plt.tight_layout()
    save_figure('08_pie_charts.png')


def create_count_plots(df):
    """
    Create count plots with categorical cross-tabulation.
    
    Args:
        df (pd.DataFrame): Input dataframe
    """
    
    print("✓ Creating count plots...")
    
    categorical_cols = df.select_dtypes(include=['object', 'category']).columns
    
    if len(categorical_cols) < 2:
        return
    
    # Select first two categorical columns
    col1, col2 = list(categorical_cols)[:2]
    
    fig, ax = plt.subplots(figsize=FIGURE_SIZE)
    
    crosstab = pd.crosstab(df[col1], df[col2])
    crosstab.plot(kind='bar', ax=ax, width=0.8)
    
    ax.set_title(f'Cross-tabulation: {col1} vs {col2}', fontweight='bold', fontsize=14)
    ax.set_xlabel(col1, fontweight='bold')
    ax.set_ylabel('Count', fontweight='bold')
    ax.legend(title=col2, bbox_to_anchor=(1.05, 1), loc='upper left')
    ax.grid(axis='y', alpha=0.3)
    plt.setp(ax.xaxis.get_majorticklabels(), rotation=45, ha='right')
    
    plt.tight_layout()
    save_figure('09_count_plots.png')


def create_pair_plot(df):
    """
    Create pair plot showing relationships between numerical variables.
    
    Args:
        df (pd.DataFrame): Input dataframe
    """
    
    print("✓ Creating pair plot (this may take a moment)...")
    
    numerical_cols = df.select_dtypes(include=[np.number]).columns
    
    if len(numerical_cols) < 2:
        return
    
    # Select subset of columns for pair plot (to avoid too many plots)
    selected_cols = list(numerical_cols)[:6]
    
    fig = plt.figure(figsize=(15, 15))
    
    pairplot = sns.pairplot(df[selected_cols], diag_kind='hist', plot_kws={'alpha': 0.6})
    pairplot.fig.suptitle('Pair Plot of Key Numerical Variables', fontsize=16, y=0.995)
    
    plt.tight_layout()
    save_figure('10_pair_plot.png')


def create_performance_analysis(df):
    """
    Create performance-specific visualizations.
    
    Args:
        df (pd.DataFrame): Input dataframe
    """
    
    print("✓ Creating performance analysis plots...")
    
    if 'performance_category' not in df.columns or 'final_grade' not in df.columns:
        return
    
    fig, axes = plt.subplots(2, 2, figsize=FIGURE_SIZE)
    
    # 1. Performance distribution
    df['performance_category'].value_counts().plot(kind='bar', ax=axes[0, 0], color='coral', edgecolor='black')
    axes[0, 0].set_title('Performance Category Distribution', fontweight='bold')
    axes[0, 0].set_ylabel('Count')
    axes[0, 0].grid(axis='y', alpha=0.3)
    plt.setp(axes[0, 0].xaxis.get_majorticklabels(), rotation=45, ha='right')
    
    # 2. Final grade by performance category
    df.boxplot(column='final_grade', by='performance_category', ax=axes[0, 1])
    axes[0, 1].set_title('Final Grade by Performance Category', fontweight='bold')
    axes[0, 1].set_xlabel('Performance Category')
    axes[0, 1].set_ylabel('Final Grade')
    plt.sca(axes[0, 1])
    plt.xticks(rotation=45, ha='right')
    
    # 3. Study intensity impact
    if 'study_intensity' in df.columns:
        df.boxplot(column='final_grade', by='study_intensity', ax=axes[1, 0])
        axes[1, 0].set_title('Final Grade by Study Intensity', fontweight='bold')
        axes[1, 0].set_xlabel('Study Intensity')
        axes[1, 0].set_ylabel('Final Grade')
        plt.sca(axes[1, 0])
        plt.xticks(rotation=45, ha='right')
    
    # 4. GPA vs Final Grade with category color
    if 'gpa' in df.columns:
        for category in df['performance_category'].unique():
            mask = df['performance_category'] == category
            axes[1, 1].scatter(df[mask]['gpa'], df[mask]['final_grade'], label=category, alpha=0.6, s=50)
        axes[1, 1].set_xlabel('GPA', fontweight='bold')
        axes[1, 1].set_ylabel('Final Grade', fontweight='bold')
        axes[1, 1].set_title('GPA vs Final Grade (colored by performance)', fontweight='bold')
        axes[1, 1].legend()
        axes[1, 1].grid(alpha=0.3)
    
    plt.tight_layout()
    save_figure('11_performance_analysis.png')


def create_summary_dashboard(df):
    """
    Create a summary dashboard with key insights.
    
    Args:
        df (pd.DataFrame): Input dataframe
    """
    
    print("✓ Creating summary dashboard...")
    
    fig = plt.figure(figsize=(20, 12))
    gs = fig.add_gridspec(3, 3, hspace=0.3, wspace=0.3)
    
    # 1. Key metrics text
    ax1 = fig.add_subplot(gs[0, :])
    ax1.axis('off')
    
    metrics_text = f"""
    DATASET SUMMARY - Student Performance Analysis
    {'=' * 80}
    Total Students: {len(df):,}  |  Total Features: {len(df.columns)}  |  Missing Values: {df.isnull().sum().sum()}
    Average Final Grade: {df['final_grade'].mean():.2f}  |  Median GPA: {df['gpa'].median():.2f}  |  Avg Study Hours: {df['study_hours_per_week'].mean():.2f}/week
    """
    
    ax1.text(0.5, 0.5, metrics_text, fontsize=11, family='monospace', 
            ha='center', va='center', bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.8))
    
    # 2. Final grade distribution
    ax2 = fig.add_subplot(gs[1, 0])
    ax2.hist(df['final_grade'], bins=20, color='skyblue', edgecolor='black', alpha=0.7)
    ax2.set_title('Final Grade Distribution', fontweight='bold')
    ax2.set_xlabel('Final Grade')
    ax2.set_ylabel('Frequency')
    ax2.grid(axis='y', alpha=0.3)
    
    # 3. Performance category
    ax3 = fig.add_subplot(gs[1, 1])
    if 'performance_category' in df.columns:
        df['performance_category'].value_counts().plot(kind='bar', ax=ax3, color='teal', edgecolor='black')
        ax3.set_title('Performance Categories', fontweight='bold')
        ax3.set_ylabel('Count')
        ax3.grid(axis='y', alpha=0.3)
        plt.setp(ax3.xaxis.get_majorticklabels(), rotation=45, ha='right')
    
    # 4. GPA distribution
    ax4 = fig.add_subplot(gs[1, 2])
    ax4.hist(df['gpa'], bins=20, color='coral', edgecolor='black', alpha=0.7)
    ax4.set_title('GPA Distribution', fontweight='bold')
    ax4.set_xlabel('GPA')
    ax4.set_ylabel('Frequency')
    ax4.grid(axis='y', alpha=0.3)
    
    # 5. Attendance impact
    ax5 = fig.add_subplot(gs[2, 0])
    ax5.scatter(df['attendance_rate'], df['final_grade'], alpha=0.6, color='purple', s=50)
    ax5.set_xlabel('Attendance Rate (%)', fontweight='bold')
    ax5.set_ylabel('Final Grade', fontweight='bold')
    ax5.set_title('Attendance vs Final Grade', fontweight='bold')
    ax5.grid(alpha=0.3)
    
    # 6. Study hours impact
    ax6 = fig.add_subplot(gs[2, 1])
    ax6.scatter(df['study_hours_per_week'], df['final_grade'], alpha=0.6, color='green', s=50)
    ax6.set_xlabel('Study Hours/Week', fontweight='bold')
    ax6.set_ylabel('Final Grade', fontweight='bold')
    ax6.set_title('Study Hours vs Final Grade', fontweight='bold')
    ax6.grid(alpha=0.3)
    
    # 7. Income level impact
    ax7 = fig.add_subplot(gs[2, 2])
    if 'family_income_level' in df.columns:
        df.boxplot(column='final_grade', by='family_income_level', ax=ax7)
        ax7.set_title('Final Grade by Income Level', fontweight='bold')
        ax7.set_xlabel('Income Level')
        ax7.set_ylabel('Final Grade')
        plt.sca(ax7)
        plt.xticks(rotation=45, ha='right')
    
    plt.suptitle('EDA Summary Dashboard - Student Performance', fontsize=16, fontweight='bold', y=0.995)
    save_figure('12_summary_dashboard.png')


def create_all_visualizations(df):
    """
    Create all visualizations.
    
    Args:
        df (pd.DataFrame): Input dataframe
    """
    
    print("\n" + "=" * 70)
    print("CREATING ALL VISUALIZATIONS")
    print("=" * 70)
    
    setup_plotting_style()
    
    create_distributions(df)
    create_boxplots(df)
    create_violinplots(df)
    create_categorical_plots(df)
    create_correlation_heatmap(df)
    create_scatter_plots(df)
    create_line_plots(df)
    create_pie_charts(df)
    create_count_plots(df)
    create_pair_plot(df)
    create_performance_analysis(df)
    create_summary_dashboard(df)
    
    print("\n" + "=" * 70)
    print("✓ ALL VISUALIZATIONS CREATED SUCCESSFULLY!")
    print("=" * 70)
