import numpy as np
import joblib
import matplotlib.pyplot as plt
import seaborn as sns
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (classification_report, confusion_matrix,
                             roc_auc_score)
from xgboost import XGBClassifier
from features.url_features import feature_names

def train():
    # Load prepared data
    print("Loading prepared data...")
    X = np.load("data/X.npy")
    y = np.load("data/y.npy")
    print(f"Loaded {len(X)} samples with {X.shape[1]} features")

    # Split into 80% training and 20% testing
    print("\nSplitting data into train/test sets...")
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y)
    print(f"Training samples: {len(X_train)}")
    print(f"Testing samples:  {len(X_test)}")

    # Scale features
    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled  = scaler.transform(X_test)

    # --- Model 1: XGBoost ---
    print("\nTraining XGBoost model...")
    xgb = XGBClassifier(
        n_estimators=300,
        max_depth=6,
        learning_rate=0.1,
        subsample=0.8,
        colsample_bytree=0.8,
        eval_metric='logloss',
        random_state=42
    )
    xgb.fit(X_train, y_train,
            eval_set=[(X_test, y_test)],
            verbose=False)
    print("XGBoost training complete!")

    # --- Model 2: Random Forest ---
    print("\nTraining Random Forest model...")
    rf = RandomForestClassifier(
        n_estimators=200,
        max_depth=20,
        min_samples_split=5,
        random_state=42,
        n_jobs=-1
    )
    rf.fit(X_train_scaled, y_train)
    print("Random Forest training complete!")

    # --- Evaluate XGBoost ---
    print("\n" + "="*50)
    print("  XGBoost Results")
    print("="*50)
    preds_xgb = xgb.predict(X_test)
    proba_xgb = xgb.predict_proba(X_test)[:, 1]
    auc_xgb   = roc_auc_score(y_test, proba_xgb)
    print(classification_report(y_test, preds_xgb,
          target_names=['Legitimate', 'Phishing']))
    print(f"ROC-AUC Score: {auc_xgb:.4f}")

    # --- Evaluate Random Forest ---
    print("\n" + "="*50)
    print("  Random Forest Results")
    print("="*50)
    preds_rf = rf.predict(X_test_scaled)
    proba_rf  = rf.predict_proba(X_test_scaled)[:, 1]
    auc_rf    = roc_auc_score(y_test, proba_rf)
    print(classification_report(y_test, preds_rf,
          target_names=['Legitimate', 'Phishing']))
    print(f"ROC-AUC Score: {auc_rf:.4f}")

    # --- Top 10 important features ---
    print("\n" + "="*50)
    print("  Top 10 Most Important Features (XGBoost)")
    print("="*50)
    names      = feature_names()
    importance = xgb.feature_importances_
    indices    = np.argsort(importance)[::-1]
    for i in range(min(10, len(names))):
        print(f"  {i+1}. {names[indices[i]]:<30} {importance[indices[i]]:.4f}")

    # --- Confusion matrix ---
    print("\nGenerating confusion matrix...")
    cm = confusion_matrix(y_test, preds_xgb)
    plt.figure(figsize=(6, 5))
    sns.heatmap(cm, annot=True, fmt='d', cmap='Blues',
                xticklabels=['Legitimate', 'Phishing'],
                yticklabels=['Legitimate', 'Phishing'])
    plt.title('XGBoost Confusion Matrix')
    plt.ylabel('Actual')
    plt.xlabel('Predicted')
    plt.tight_layout()
    plt.savefig('data/confusion_matrix.png')
    print("Saved confusion_matrix.png to data/ folder")

    # --- Save models ---
    print("\nSaving models...")
    joblib.dump(xgb,    "models/xgb_model.pkl")
    joblib.dump(rf,     "models/rf_model.pkl")
    joblib.dump(scaler, "models/scaler.pkl")
    print("Saved xgb_model.pkl")
    print("Saved rf_model.pkl")
    print("Saved scaler.pkl")
    print("\nAll done! Models are ready to use.")

if __name__ == "__main__":
    train()