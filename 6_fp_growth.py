# ================================================================================
# TOPIC 5: FP-GROWTH / FP-PATH (FREQUENT PATTERN TREE AND PATH MINING)
# Focus: High-speed, memory-efficient frequent pattern mining via FP-Tree prefix paths and conditional pattern bases on large datasets.
# ================================================================================

# Exercise 5.1: Enterprise Multi-Year Retail Basket Mining (FP-Tree vs. Apriori Benchmark)
# Task Type: Frequent Pattern Path Mining
# Business Problem: Construct an FP-Tree across more than 1 million retail transaction rows to extract frequent item paths, benchmarking memory footprint and runtime against Apriori.
# Portfolio Value: Proves the candidate understands algorithmic scalability and why production systems favor FP-Growth over candidate generation.
# Dataset Name: Online Retail II Dataset (UCI ML Repository)
# Dataset Link: https://archive.ics.uci.edu/ml/datasets/online+retail+II

import pandas as pd
from mlxtend.frequent_patterns import fpgrowth, association_rules

# STEP 2: LOAD DATASET
df = pd.read_csv('online_retail_Year_2009-2010.csv')
print("\n DATASET SHAPE:")
print("before drop", df.shape)

# data cleaning
df = df.dropna(subset=['Invoice', 'Description'])
print("after drop", df.shape)
print("\nCOLUMNS:")
print(df.columns.tolist())

# ==========================================
# BASKET FORMAT TRANSFORMATION 
# ==========================================
print("\nTransforming transactions into basket format...")
basket = (df.groupby(['Invoice', 'Description'])['Quantity']
          .sum().unstack().reset_index().fillna(0)
          .set_index('Invoice'))

# Convert quantities into binary format (1 if purchased, 0 otherwise)
basket_sets = basket.map(lambda x: 1 if x > 0 else 0)

# findout frequent itemsets 
frequent_itemsets = fpgrowth(basket_sets, min_support=0.02, use_colnames=True)
print("\nFREQUENT ITEMSETS")
print("-" * 60)

# sorting
frequent_itemsets = frequent_itemsets.sort_values("support", ascending=False)
print(frequent_itemsets.head(50))

# exit(1)
rules = association_rules(frequent_itemsets, metric="confidence", min_threshold=0.20)
rules = rules[rules['lift'] > 1]
rules = rules.sort_values("lift", ascending=False)

# print rules iteration
for index, rule in rules.iterrows():
    print(f"{' '.join(rule['antecedents'])} -> {' '.join(rule['consequents'])} {round(rule['support'],2)} {round(rule['confidence'],2)} {round(rule['lift'],2)}")

# task export result into excel.
# ==========================================
# writing data into excel file 
# ==========================================

# 1. Convert frozensets to comma-separated strings for Excel compatibility
rules['antecedents'] = rules['antecedents'].apply(lambda item: ','.join(list(item)))
rules['consequents'] = rules['consequents'].apply(lambda item: ', '.join(list(item)))

# 2. (Optional) Round the numerical metrics to an exact number of decimal places
numeric_columns = ['support', 'confidence', 'lift']
for col in numeric_columns:
    if col in rules.columns:
        rules[col] = rules[col].round(2)

# write only selected columns into files
file_name = "fpgrowth_filtered_rules.xlsx"

rules[['antecedents', 'consequents', 'support', 'confidence', 'lift']].to_excel(file_name, index=False)

print("FP-Growth rules successfully saved to Excel!")