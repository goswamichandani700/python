# ================================================================================
# TOPIC 7: DECISION TREE - 3 CLASSIFICATION AND 2 REGRESSION
# Focus: White-box model interpretability, rule extraction for executives, cost-complexity pruning (ccp_alpha), and non-linear threshold splits.
# ================================================================================

# Exercise 7.1: HR Employee Attrition Root-Cause and Rule Explainer
# Task Type: Classification
# Business Problem: Train and prune a Decision Tree to predict employee turnover, exporting visual decision rules (overtime, low monthly income, commute distance) for HR directors.
# Portfolio Value: Shows ability to translate ML splits into actionable HR policy interventions.
# Dataset Name: IBM HR Analytics Employee Attrition and Performance (Kaggle)
# Dataset Link: https://www.kaggle.com/datasets/pavansubhasht/ibm-hr-analytics-attrition-dataset

from sklearn.preprocessing import StandardScaler
import kagglehub
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score

# --------------------------------------------------
# 1. Download dataset from Kaggle
# --------------------------------------------------
path = kagglehub.dataset_download(
    "pavansubhasht/ibm-hr-analytics-attrition-dataset"
)

# --------------------------------------------------
# 2. Load dataset
# --------------------------------------------------
df = pd.read_csv(path + "/WA_Fn-UseC_-HR-Employee-Attrition.csv")
print(df.shape)
print(df.columns.to_list())
# exit(1)
# --------------------------------------------------
# 3. Clean column names
# --------------------------------------------------
df.columns = df.columns.str.strip()

# --------------------------------------------------
# 4. Convert categorical values into numbers
# --------------------------------------------------
# Binary mappings
df["Attrition"] = df["Attrition"].str.strip().map({
    "Yes": 1,
    "No": 0
})

df["OverTime"] = df["OverTime"].str.strip().map({
    "Yes": 1,
    "No": 0
})

df["Gender"] = df["Gender"].str.strip().map({
    "Male": 1,
    "Female": 0
})

# Multi-class categorical encoding using pd.get_dummies (One-Hot Encoding)
# This automatically handles columns like BusinessTravel, Department, EducationField, JobRole, and MaritalStatus
df = pd.get_dummies(
    df, 
    columns=[
        "BusinessTravel", 
        "Department", 
        "EducationField", 
        "JobRole", 
        "MaritalStatus"
    ], 
    drop_first=True
)

# Drop constant or unnecessary columns if present
if "Over18" in df.columns:
    df = df.drop(columns=["Over18"])
if "EmployeeCount" in df.columns:
    df = df.drop(columns=["EmployeeCount"])
if "StandardHours" in df.columns:
    df = df.drop(columns=["StandardHours"])
if "EmployeeNumber" in df.columns:
    df = df.drop(columns=["EmployeeNumber"])

# --------------------------------------------------
# 5. Select input features and target
# --------------------------------------------------
X = df.drop(columns=["Attrition"])
y = df["Attrition"]

# Scale numerical features
scaler = StandardScaler()
X = scaler.fit_transform(X)

# --------------------------------------------------
# 6. Split data
# --------------------------------------------------
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.20, random_state=42
)

# --------------------------------------------------
# 7. Create Decision Tree with Pruning
# --------------------------------------------------
model = DecisionTreeClassifier(
    criterion="gini", 
    ccp_alpha=0.002, 
    random_state=42
)

# --------------------------------------------------
# 8. Train model
# --------------------------------------------------
model.fit(X_train, y_train)

# --------------------------------------------------
# 9. Make prediction & Check accuracy
# --------------------------------------------------
y_pred = model.predict(X_test)
accuracy = accuracy_score(y_test, y_pred)
print("Accuracy:", accuracy)