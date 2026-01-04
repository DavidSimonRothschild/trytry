#!/usr/bin/env python3
"""Simple Machine Learning examples with scikit-learn."""

import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.linear_model import LogisticRegression, LinearRegression
from sklearn.ensemble import RandomForestClassifier, RandomForestRegressor
from sklearn.metrics import (
    accuracy_score, classification_report, confusion_matrix,
    mean_squared_error, r2_score
)
import warnings
warnings.filterwarnings('ignore')

def generate_classification_data(n=500):
    """Generate synthetic classification dataset."""
    np.random.seed(42)
    
    # Features
    X = np.random.randn(n, 4)
    
    # Target based on features with some noise
    y = (X[:, 0] + X[:, 1] * 0.5 - X[:, 2] * 0.3 + np.random.randn(n) * 0.5 > 0).astype(int)
    
    feature_names = ['feature_1', 'feature_2', 'feature_3', 'feature_4']
    df = pd.DataFrame(X, columns=feature_names)
    df['target'] = y
    
    return df

def generate_regression_data(n=500):
    """Generate synthetic regression dataset."""
    np.random.seed(123)
    
    X = np.random.randn(n, 3)
    y = 3 * X[:, 0] + 2 * X[:, 1] - X[:, 2] + np.random.randn(n) * 0.5
    
    df = pd.DataFrame(X, columns=['x1', 'x2', 'x3'])
    df['target'] = y
    
    return df

def classification_example():
    """Run classification example."""
    print("=" * 60)
    print("CLASSIFICATION EXAMPLE")
    print("=" * 60)
    
    # Generate data
    df = generate_classification_data()
    X = df.drop('target', axis=1)
    y = df['target']
    
    # Split data
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )
    
    # Scale features
    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)
    
    # Models to compare
    models = {
        'Logistic Regression': LogisticRegression(random_state=42),
        'Random Forest': RandomForestClassifier(n_estimators=100, random_state=42)
    }
    
    results = {}
    
    for name, model in models.items():
        print(f"\n--- {name} ---")
        
        # Train
        model.fit(X_train_scaled, y_train)
        
        # Predict
        y_pred = model.predict(X_test_scaled)
        
        # Evaluate
        accuracy = accuracy_score(y_test, y_pred)
        cv_scores = cross_val_score(model, X_train_scaled, y_train, cv=5)
        
        results[name] = {
            'accuracy': accuracy,
            'cv_mean': cv_scores.mean(),
            'cv_std': cv_scores.std()
        }
        
        print(f"Test Accuracy: {accuracy:.4f}")
        print(f"CV Score: {cv_scores.mean():.4f} (+/- {cv_scores.std():.4f})")
        print(f"\nConfusion Matrix:\n{confusion_matrix(y_test, y_pred)}")
    
    # Feature importance (Random Forest)
    rf_model = models['Random Forest']
    importance = pd.DataFrame({
        'feature': X.columns,
        'importance': rf_model.feature_importances_
    }).sort_values('importance', ascending=False)
    
    print("\n--- Feature Importance (Random Forest) ---")
    print(importance.to_string(index=False))
    
    return results

def regression_example():
    """Run regression example."""
    print("\n" + "=" * 60)
    print("REGRESSION EXAMPLE")
    print("=" * 60)
    
    # Generate data
    df = generate_regression_data()
    X = df.drop('target', axis=1)
    y = df['target']
    
    # Split data
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )
    
    # Models to compare
    models = {
        'Linear Regression': LinearRegression(),
        'Random Forest Regressor': RandomForestRegressor(n_estimators=100, random_state=42)
    }
    
    results = {}
    
    for name, model in models.items():
        print(f"\n--- {name} ---")
        
        # Train
        model.fit(X_train, y_train)
        
        # Predict
        y_pred = model.predict(X_test)
        
        # Evaluate
        mse = mean_squared_error(y_test, y_pred)
        rmse = np.sqrt(mse)
        r2 = r2_score(y_test, y_pred)
        
        results[name] = {'rmse': rmse, 'r2': r2}
        
        print(f"RMSE: {rmse:.4f}")
        print(f"R² Score: {r2:.4f}")
        
        # Coefficients for Linear Regression
        if hasattr(model, 'coef_'):
            print(f"\nCoefficients:")
            for feat, coef in zip(X.columns, model.coef_):
                print(f"  {feat}: {coef:.4f}")
    
    return results

def clustering_example():
    """Simple clustering example."""
    from sklearn.cluster import KMeans
    from sklearn.metrics import silhouette_score
    
    print("\n" + "=" * 60)
    print("CLUSTERING EXAMPLE (K-Means)")
    print("=" * 60)
    
    # Generate data
    np.random.seed(42)
    n_samples = 300
    
    # Create 3 clusters
    cluster1 = np.random.randn(n_samples // 3, 2) + [0, 0]
    cluster2 = np.random.randn(n_samples // 3, 2) + [5, 5]
    cluster3 = np.random.randn(n_samples // 3, 2) + [0, 5]
    
    X = np.vstack([cluster1, cluster2, cluster3])
    
    # Find optimal k using elbow method
    print("\nElbow Method (Inertia):")
    for k in range(2, 6):
        kmeans = KMeans(n_clusters=k, random_state=42, n_init=10)
        kmeans.fit(X)
        silhouette = silhouette_score(X, kmeans.labels_)
        print(f"  k={k}: Inertia={kmeans.inertia_:.2f}, Silhouette={silhouette:.4f}")
    
    # Final model with k=3
    kmeans = KMeans(n_clusters=3, random_state=42, n_init=10)
    labels = kmeans.fit_predict(X)
    
    print(f"\nCluster Centers:\n{kmeans.cluster_centers_}")
    print(f"\nCluster Distribution: {np.bincount(labels)}")

if __name__ == "__main__":
    classification_example()
    regression_example()
    clustering_example()
