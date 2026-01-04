#!/usr/bin/env python3
"""Data cleaning and preprocessing utilities."""

import numpy as np
import pandas as pd

def generate_messy_data(n=100):
    """Generate messy dataset with common data quality issues."""
    np.random.seed(42)
    
    data = {
        'id': range(1, n + 1),
        'name': [f'Person_{i}' if np.random.random() > 0.1 else None for i in range(n)],
        'age': [np.random.randint(18, 80) if np.random.random() > 0.15 else np.nan for _ in range(n)],
        'salary': [np.random.randint(30000, 150000) if np.random.random() > 0.1 else -999 for _ in range(n)],
        'department': np.random.choice(['Sales', 'IT', 'HR', 'Marketing', '  IT  ', 'sales', None], n),
        'hire_date': [f'202{np.random.randint(0,4)}-{np.random.randint(1,13):02d}-{np.random.randint(1,29):02d}' 
                      if np.random.random() > 0.1 else 'invalid' for _ in range(n)],
        'email': [f'user{i}@company.com' if np.random.random() > 0.2 else 'N/A' for i in range(n)]
    }
    
    # Add some duplicates
    df = pd.DataFrame(data)
    duplicates = df.sample(5)
    df = pd.concat([df, duplicates], ignore_index=True)
    
    return df

def analyze_data_quality(df):
    """Analyze data quality issues."""
    print("=" * 60)
    print("DATA QUALITY REPORT")
    print("=" * 60)
    
    print(f"\nDataset Shape: {df.shape}")
    
    # Missing values
    print("\n--- Missing Values ---")
    missing = df.isnull().sum()
    missing_pct = (missing / len(df) * 100).round(2)
    missing_report = pd.DataFrame({
        'missing_count': missing,
        'missing_pct': missing_pct
    })
    print(missing_report[missing_report['missing_count'] > 0])
    
    # Duplicates
    duplicates = df.duplicated().sum()
    print(f"\n--- Duplicates ---")
    print(f"Duplicate rows: {duplicates}")
    
    # Unique values
    print("\n--- Unique Values ---")
    for col in df.columns:
        print(f"  {col}: {df[col].nunique()} unique values")
    
    return missing_report

def clean_data(df):
    """Clean the messy dataset."""
    print("\n" + "=" * 60)
    print("CLEANING DATA")
    print("=" * 60)
    
    df_clean = df.copy()
    
    # 1. Remove duplicates
    initial_rows = len(df_clean)
    df_clean = df_clean.drop_duplicates()
    print(f"\n1. Removed {initial_rows - len(df_clean)} duplicate rows")
    
    # 2. Handle missing names
    df_clean['name'] = df_clean['name'].fillna('Unknown')
    print("2. Filled missing names with 'Unknown'")
    
    # 3. Handle missing/invalid ages
    df_clean['age'] = df_clean['age'].fillna(df_clean['age'].median())
    print(f"3. Filled missing ages with median ({df_clean['age'].median():.0f})")
    
    # 4. Fix invalid salary values
    df_clean.loc[df_clean['salary'] < 0, 'salary'] = np.nan
    df_clean['salary'] = df_clean['salary'].fillna(df_clean['salary'].median())
    print("4. Fixed invalid salary values (-999 -> median)")
    
    # 5. Standardize department names
    df_clean['department'] = df_clean['department'].str.strip().str.title()
    df_clean['department'] = df_clean['department'].fillna('Unknown')
    print("5. Standardized department names (stripped whitespace, title case)")
    
    # 6. Fix invalid dates
    df_clean['hire_date'] = pd.to_datetime(df_clean['hire_date'], errors='coerce')
    invalid_dates = df_clean['hire_date'].isnull().sum()
    print(f"6. Converted dates (found {invalid_dates} invalid dates)")
    
    # 7. Clean email
    df_clean.loc[df_clean['email'] == 'N/A', 'email'] = None
    print("7. Replaced 'N/A' emails with None")
    
    return df_clean

def add_features(df):
    """Add derived features."""
    print("\n" + "=" * 60)
    print("FEATURE ENGINEERING")
    print("=" * 60)
    
    df_feat = df.copy()
    
    # Age groups
    df_feat['age_group'] = pd.cut(
        df_feat['age'], 
        bins=[0, 30, 45, 60, 100],
        labels=['Young', 'Middle', 'Senior', 'Veteran']
    )
    print("1. Created age_group feature")
    
    # Salary brackets
    df_feat['salary_bracket'] = pd.qcut(
        df_feat['salary'], 
        q=4, 
        labels=['Low', 'Medium', 'High', 'Very High']
    )
    print("2. Created salary_bracket feature")
    
    # Tenure (if hire_date is valid)
    if df_feat['hire_date'].notna().any():
        df_feat['tenure_days'] = (pd.Timestamp.now() - df_feat['hire_date']).dt.days
        print("3. Calculated tenure_days")
    
    # Has email flag
    df_feat['has_email'] = df_feat['email'].notna()
    print("4. Created has_email flag")
    
    return df_feat

if __name__ == "__main__":
    # Generate messy data
    print("Generating messy dataset...")
    df_messy = generate_messy_data(100)
    
    print("\nSample of messy data:")
    print(df_messy.head(10).to_string())
    
    # Analyze quality
    analyze_data_quality(df_messy)
    
    # Clean data
    df_clean = clean_data(df_messy)
    
    # Add features
    df_final = add_features(df_clean)
    
    print("\n" + "=" * 60)
    print("FINAL DATASET")
    print("=" * 60)
    print(f"\nShape: {df_final.shape}")
    print(f"\nColumns: {list(df_final.columns)}")
    print(f"\nSample:")
    print(df_final.head().to_string())
    
    # Save
    df_final.to_csv('data_science/cleaned_data.csv', index=False)
    print("\nSaved to data_science/cleaned_data.csv")
