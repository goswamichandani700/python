# ================================================================================
# TOPIC 1: DBSCAN (DENSITY-BASED SPATIAL CLUSTERING)
# Focus: Geospatial hotspot discovery, non-linear customer segmentation, and unsupervised anomaly/fraud isolation.
# ================================================================================

# Exercise 1.1: Ride-Sharing Pickup Hotspot and Dead-Zone Mapping
# Task Type: Clustering / Geospatial Analytics
# Business Problem: Cluster raw GPS pickup coordinates (Latitude, Longitude) to identify high-density surge-pricing zones and isolate remote, unprofitable pickup requests as noise.
# Portfolio Value: Demonstrates ability to apply the Haversine distance metric on geospatial data for logistics, food delivery, and mobility companies.
# Dataset Name: Uber Pickups in New York City (Kaggle)
# Dataset Link: https://www.kaggle.com/datasets/fivethirtyeight/uber-pickups-in-new-york-city


import pandas as pd
import matplotlib.pyplot as plt
from sklearn.cluster import DBSCAN

# 1. Download real Uber NYC Pickups coordinate data (April 2014)
url = "https://raw.githubusercontent.com/fivethirtyeight/uber-tlc-foil-response/master/uber-trip-data/uber-raw-data-apr14.csv"

# load data
df = pd.read_csv(url)

# filter column 
X = df[
    [
        "Lat",
        "Lon"
    ]
]

# remove blank rows and take a sample of 5000 rows to prevent MemoryError
X = X.dropna().sample(n=5000, random_state=42)

print(len(X))
print(X.head(20))

# create model 
model = DBSCAN(eps=0.002, min_samples=10)

# train model
model.fit_predict(X)

labels = model.labels_

# add labels into dataframe
X['labels'] = labels

print("Cluster wise count")
print(X['labels'].value_counts())
print(X.head(20))

# create scatter plot
plt.figure(figsize=(10, 8))

# create chart (Lon on X-axis, Lat on Y-axis for correct map orientation)
plt.scatter(X['Lon'], X['Lat'], c=X['labels'], s=10, cmap='viridis')
plt.title("DBSCAN - Uber NYC Pickup Hotspots")
plt.xlabel("Longitude")
plt.ylabel("Latitude")
plt.grid(True)
plt.show()