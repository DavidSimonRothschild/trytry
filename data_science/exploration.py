#!/usr/bin/env python3
"""Data exploration and visualization examples."""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

def generate_sample_data(n=200):
    """Generate synthetic dataset for exploration."""
    np.random.seed(42)
    
    data = {
        'age': np.random.randint(18, 65, n),
        'income': np.random.normal(50000, 15000, n).clip(20000, 120000),
        'spending_score': np.random.randint(1, 100, n),
        'category': np.random.choice(['A', 'B', 'C', 'D'], n),
        'is_member': np.random.choice([True, False], n, p=[0.3, 0.7])
    }
    
    # Add correlated feature
    data['savings'] = data['income'] * np.random.uniform(0.05, 0.25, n)
    
    return pd.DataFrame(data)

def basic_stats(df):
    """Print basic statistics."""
    print("=" * 50)
    print("BASIC STATISTICS")
    print("=" * 50)
    print(f"\nShape: {df.shape}")
    print(f"\nData Types:\n{df.dtypes}")
    print(f"\nDescriptive Statistics:\n{df.describe()}")
    print(f"\nMissing Values:\n{df.isnull().sum()}")

def correlation_analysis(df):
    """Analyze correlations between numeric columns."""
    print("\n" + "=" * 50)
    print("CORRELATION MATRIX")
    print("=" * 50)
    numeric_cols = df.select_dtypes(include=[np.number]).columns
    corr_matrix = df[numeric_cols].corr()
    print(corr_matrix.round(3))
    return corr_matrix

def group_analysis(df):
    """Group-wise analysis."""
    print("\n" + "=" * 50)
    print("GROUP ANALYSIS BY CATEGORY")
    print("=" * 50)
    grouped = df.groupby('category').agg({
        'income': ['mean', 'std'],
        'spending_score': ['mean', 'median'],
        'is_member': 'sum'
    }).round(2)
    print(grouped)

def create_visualizations(df, save_path='data_science/plots'):
    """Create and save visualizations."""
    import os
    os.makedirs(save_path, exist_ok=True)
    
    # Set style
    plt.style.use('seaborn-v0_8-whitegrid')
    
    # 1. Distribution plots
    fig, axes = plt.subplots(2, 2, figsize=(12, 10))
    
    axes[0, 0].hist(df['age'], bins=20, edgecolor='black', alpha=0.7)
    axes[0, 0].set_title('Age Distribution')
    axes[0, 0].set_xlabel('Age')
    
    axes[0, 1].hist(df['income'], bins=20, edgecolor='black', alpha=0.7, color='green')
    axes[0, 1].set_title('Income Distribution')
    axes[0, 1].set_xlabel('Income')
    
    axes[1, 0].scatter(df['income'], df['savings'], alpha=0.5)
    axes[1, 0].set_title('Income vs Savings')
    axes[1, 0].set_xlabel('Income')
    axes[1, 0].set_ylabel('Savings')
    
    df['category'].value_counts().plot(kind='bar', ax=axes[1, 1], color='coral')
    axes[1, 1].set_title('Category Distribution')
    axes[1, 1].set_xlabel('Category')
    
    plt.tight_layout()
    plt.savefig(f'{save_path}/distributions.png', dpi=150)
    plt.close()
    
    # 2. Correlation heatmap
    plt.figure(figsize=(8, 6))
    numeric_cols = df.select_dtypes(include=[np.number]).columns
    sns.heatmap(df[numeric_cols].corr(), annot=True, cmap='coolwarm', center=0)
    plt.title('Correlation Heatmap')
    plt.tight_layout()
    plt.savefig(f'{save_path}/correlation_heatmap.png', dpi=150)
    plt.close()
    
    # 3. Box plots by category
    fig, axes = plt.subplots(1, 2, figsize=(12, 5))
    
    df.boxplot(column='income', by='category', ax=axes[0])
    axes[0].set_title('Income by Category')
    
    df.boxplot(column='spending_score', by='category', ax=axes[1])
    axes[1].set_title('Spending Score by Category')
    
    plt.suptitle('')
    plt.tight_layout()
    plt.savefig(f'{save_path}/boxplots.png', dpi=150)
    plt.close()
    
    print(f"\nPlots saved to {save_path}/")

if __name__ == "__main__":
    # Generate data
    df = generate_sample_data(300)
    
    # Run analyses
    basic_stats(df)
    correlation_analysis(df)
    group_analysis(df)
    
    # Create visualizations
    create_visualizations(df)
    
    # Save dataset
    df.to_csv('data_science/sample_data.csv', index=False)
    print("\nDataset saved to data_science/sample_data.csv")
