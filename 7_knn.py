# ================================================================================
# TOPIC 6: K-NEAREST NEIGHBORS (KNN) - 3 CLASSIFICATION AND 2 REGRESSION
# Focus: Feature scaling (StandardScaler), distance metric selection (Euclidean vs. Manhattan), and similarity-based inference.
# ================================================================================

# Exercise 6.1: Telecom Subscriber Churn Early-Warning System
# Task Type: Classification
# Business Problem: Predict whether a telecom customer will cancel their subscription based on tenure, contract type, and monthly charges, tuning k using cross-validation.
# Portfolio Value: Highlights the critical impact of feature scaling and F1/Recall optimization in customer retention.
# Dataset Name: Telco Customer Churn Dataset (Kaggle)
# Dataset Link: https://www.kaggle.com/datasets/blastchar/telco-customer-churn
# pip install imbalanced-learn kagglehub


import pandas as pd
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import (
    confusion_matrix,
    precision_score,
    recall_score,
    f1_score,
    roc_auc_score
)
import kagglehub
from imblearn.over_sampling import SMOTE

# ============================================================
# 1. Download & Data Preparation
# ============================================================
path = kagglehub.dataset_download("blastchar/telco-customer-churn")

df = pd.read_csv(path + "/WA_Fn-UseC_-Telco-Customer-Churn.csv")
print("Original Dataset Shape:", df.shape)
print(df.columns)

# Drop unique identifier
if 'customerID' in df.columns:
    df = df.drop(columns=['customerID'])

# Convert TotalCharges to numeric, handling blank spaces as NaN, then fill with median (Fixed assignment)
df['TotalCharges'] = pd.to_numeric(df['TotalCharges'], errors='coerce')
df['TotalCharges'] = df['TotalCharges'].fillna(df['TotalCharges'].median())

# Target Variable Mapping
df['Churn'] = df['Churn'].map({'Yes': 1, 'No': 0})
y = df['Churn']

# Binary Fields (Explicit Mapping)
df['gender'] = df['gender'].map({'Female': 0, 'Male': 1})
df['Partner'] = df['Partner'].map({'Yes': 1, 'No': 0})
df['Dependents'] = df['Dependents'].map({'Yes': 1, 'No': 0})
df['PhoneService'] = df['PhoneService'].map({'Yes': 1, 'No': 0})
df['PaperlessBilling'] = df['PaperlessBilling'].map({'Yes': 1, 'No': 0})

# Nominal / Multi-class Fields (One-Hot Encoding)
nominal_columns = [
    'MultipleLines', 'InternetService', 'OnlineSecurity', 'OnlineBackup', 
    'DeviceProtection', 'TechSupport', 'StreamingTV', 'StreamingMovies', 
    'Contract', 'PaymentMethod'
]
df = pd.get_dummies(df, columns=nominal_columns, drop_first=True, dtype=int)

X = df.drop(['Churn'], axis=1)

print("Processed Dataset Shape:", X.shape)
print("Target Shape:", len(y))

# ============================================================
# 2. Train-Test Split
# ============================================================
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

# ============================================================
# 3. Feature Scaling
# ============================================================
scaler = StandardScaler()
# Fit ONLY on training data to prevent data leakage, then transform both
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

# ============================================================
# 4. SMOTE (Balancing the Classes)
# ============================================================
print("Applying SMOTE to balance the training data...")
smote = SMOTE(random_state=42)
X_train_balanced, y_train_balanced = smote.fit_resample(X_train_scaled, y_train)
print(f"Balanced Training Data Shape: {X_train_balanced.shape}")


# ============================================================
# 6. Create KNN Model
# ============================================================
knn = KNeighborsClassifier(n_neighbors=5)

# Train on the balanced SMOTE data
knn.fit(X_train_balanced, y_train_balanced)

y_pred = knn.predict(X_test_scaled)

# ============================================================
# 7. Confusion Matrix
# ============================================================
cm = confusion_matrix(y_test, y_pred)
TN, FP, FN, TP = cm.ravel()

# ============================================================
# 8. Precision, Recall, F1 Score
# ============================================================
precision = precision_score(y_test, y_pred)
recall = recall_score(y_test, y_pred)
f1 = f1_score(y_test, y_pred)

# ============================================================
# 9. ROC and AUC
# ============================================================
y_probability = knn.predict_proba(X_test_scaled)[:, 1]
auc = roc_auc_score(y_test, y_probability)

# ============================================================
# 10. Print Results
# ============================================================
print("\n========================================")
print("   TELCO CUSTOMER CHURN PREDICTION")
print("========================================")
print(f"Precision   : {precision:.4f}")
print(f"Recall      : {recall:.4f}")
print(f"F1 Score    : {f1:.4f}")
print(f"AUC         : {auc:.4f}")
print("\nConfusion Matrix:")
print(cm)
print("\nConfusion Matrix Values:")
print("True Negative :", TN)
print("False Positive:", FP)
print("False Negative:", FN)
print("True Positive :", TP)