"""
Data Generation Module
Generates synthetic dataset for EDA analysis
"""

import pandas as pd
import numpy as np
from config import DATASET_SIZE, RANDOM_SEED, DATA_PATH, RAW_DATASET_NAME
import os


def generate_synthetic_dataset():
    """
    Generate a realistic synthetic dataset for Student Performance Analysis.
    
    The dataset includes:
    - Student demographics
    - Academic performance metrics
    - Study habits
    - Socioeconomic factors
    - Exam scores
    
    Returns:
        pd.DataFrame: Generated synthetic dataset
    """
    
    # Set random seed for reproducibility
    np.random.seed(RANDOM_SEED)
    
    print("=" * 70)
    print("GENERATING SYNTHETIC DATASET")
    print("=" * 70)
    
    n_samples = DATASET_SIZE
    
    # Create dataset
    data = {
        # Student demographics
        'student_id': np.arange(1, n_samples + 1),
        'gender': np.random.choice(['Male', 'Female', 'Other'], n_samples, p=[0.45, 0.45, 0.1]),
        'age': np.random.randint(18, 26, n_samples),
        
        # Academic background
        'gpa': np.round(np.random.normal(3.2, 0.5, n_samples), 2),
        'attendance_rate': np.round(np.random.uniform(50, 100, n_samples), 1),
        
        # Study habits
        'study_hours_per_week': np.round(np.random.exponential(5, n_samples) + 2, 1),
        'assignments_completed': np.random.randint(30, 100, n_samples),
        
        # Socioeconomic factors
        'family_income_level': np.random.choice(['Low', 'Middle', 'High'], n_samples, p=[0.3, 0.5, 0.2]),
        'is_first_generation': np.random.choice([0, 1], n_samples, p=[0.7, 0.3]),
        
        # Exam scores
        'midterm_score': np.round(np.random.normal(72, 12, n_samples), 1),
        'final_score': np.round(np.random.normal(75, 13, n_samples), 1),
        'quiz_average': np.round(np.random.normal(70, 11, n_samples), 1),
        
        # Engagement metrics
        'class_participation_score': np.random.randint(20, 100, n_samples),
        'project_score': np.round(np.random.normal(78, 10, n_samples), 1),
        
        # Additional factors
        'previous_failures': np.random.choice([0, 1, 2, 3], n_samples, p=[0.7, 0.2, 0.07, 0.03]),
        'has_scholarship': np.random.choice([0, 1], n_samples, p=[0.75, 0.25]),
        'campus_location': np.random.choice(['Downtown', 'Suburb', 'Rural'], n_samples, p=[0.4, 0.45, 0.15]),
    }
    
    df = pd.DataFrame(data)
    
    # Create derived column: final_grade
    df['final_grade'] = np.round((df['midterm_score'] * 0.3 + 
                                   df['final_score'] * 0.4 + 
                                   df['quiz_average'] * 0.2 + 
                                   df['project_score'] * 0.1), 1)
    
    # Reorder columns
    column_order = ['student_id', 'gender', 'age', 'gpa', 'attendance_rate', 
                   'study_hours_per_week', 'assignments_completed', 'family_income_level',
                   'is_first_generation', 'midterm_score', 'final_score', 'quiz_average',
                   'class_participation_score', 'project_score', 'final_grade',
                   'previous_failures', 'has_scholarship', 'campus_location']
    
    df = df[column_order]
    
    # Introduce some missing values randomly (5% of data)
    np.random.seed(RANDOM_SEED)
    missing_indices = np.random.choice(df.index, size=int(0.05 * len(df)), replace=False)
    missing_columns = np.random.choice(df.columns[4:], size=len(missing_indices))
    
    for idx, col in zip(missing_indices, missing_columns):
        df.loc[idx, col] = np.nan
    
    # Save raw dataset
    os.makedirs(DATA_PATH, exist_ok=True)
    raw_file_path = DATA_PATH + RAW_DATASET_NAME
    df.to_csv(raw_file_path, index=False)
    
    print(f"\n✓ Synthetic dataset generated successfully!")
    print(f"✓ Dataset saved to: {raw_file_path}")
    print(f"✓ Dataset shape: {df.shape}")
    print(f"\nDataset preview (first 5 rows):")
    print(df.head())
    
    return df
