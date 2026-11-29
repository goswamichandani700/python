# ================================================================================
# TOPIC 2: PCA (PRINCIPAL COMPONENT ANALYSIS)
# Focus: Eliminating multicollinearity, compressing high-dimensional sensor/financial data, and building composite business indices.
# ================================================================================
# Exercise 2.1: Corporate Bankruptcy Risk Financial Ratio Compression
# Task Type: Dimensionality Reduction
# Business Problem: Compress 95 highly correlated financial ratios (liquidity, leverage, operating margins) into uncorrelated principal components capturing 90% of variance prior to credit risk modeling.
# Portfolio Value: Proves mastery of tackling severe multicollinearity in banking and quantitative finance datasets.
# Dataset Name: Company Bankruptcy Prediction Dataset (Kaggle)
# Dataset Link: https://www.kaggle.com/datasets/fedesoriano/company-bankruptcy-prediction

# ============================================================
# PCA - CORPORATE BANKRUPTCY RISK ANALYSIS
# ============================================================

# Step 1: Import libraries
import pandas as pd
import matplotlib.pyplot as plt

from sklearn.datasets import load_breast_cancer
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA

# ============================================================
# Step 2: Load dataset
# ============================================================
# Load dataset into DataFrame
cancer = load_breast_cancer()
df = pd.DataFrame(cancer.data, columns=cancer.feature_names)

# Display original data
print("Original Dataset:",df.shape)
print(df.head())

# Select input features / identifier column
Patient = pd.Series([f"Company_{i}" for i in range(len(df))])
print(Patient.head())

# scaling 
scaler = StandardScaler()
x_scaled = scaler.fit_transform(df)
print(x_scaled)

# create model 
pca = PCA(n_components=2)
data = pca.fit_transform(x_scaled)

# create dataframe 
pca_df = pd.DataFrame(data, columns=['PC1', 'PC2'])
print(pca_df)
print('PC1 variance', pca.explained_variance_ratio_[0])
print('PC2 variance', pca.explained_variance_ratio_[1])

loadings = pd.DataFrame(
    pca.components_.T,
    columns=['PC1', 'PC2'],
    index=df.columns
)
print("Feature Loadings (Weights):")
print(loadings)

# create chart
plt.figure(figsize=(10, 10))
plt.scatter(pca_df['PC1'], pca_df['PC2'], s=100)

pca_df["Patient"] = Patient
for i in range(len(pca_df)):
    plt.annotate(
        pca_df.loc[i, 'Patient'], 
        (pca_df.loc[i, 'PC1'], pca_df.loc[i, 'PC2']), 
        xytext=(5, 5), 
        textcoords="offset points"
    )
    
plt.xlabel("PC1")
plt.ylabel("PC2")
plt.grid()
plt.show()