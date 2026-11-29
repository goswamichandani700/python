# ================================================================================
# TOPIC 3: t-SNE (t-DISTRIBUTED STOCHASTIC NEIGHBOR EMBEDDING)
# Focus: Non-linear 2D/3D manifold visualization, auditing high-dimensional embeddings, and visually validating business segments.
# ================================================================================

# Exercise 3.1: E-Commerce Fashion Catalog Visual Similarity Audit
# Task Type: Manifold Visualization
# Business Problem: Project 784-dimensional apparel images onto an interactive 2D map so merchandising teams can visually spot mislabeled clothing items and overlapping product lines.
# Portfolio Value: Demonstrates practical catalog quality assurance for computer vision and retail e-commerce roles.
# Dataset Name: Fashion-MNIST Dataset (Kaggle)
# Dataset Link: https://www.kaggle.com/datasets/zalando-research/fashionmnist

# ---------------------------------------------------------
# T-SNE EXAMPLE
# Fashion-MNIST Catalog Visual Similarity Audit
# ---------------------------------------------------------
# Import required libraries
import matplotlib.pyplot as plt
import numpy as np

from sklearn.datasets import fetch_openml
from sklearn.preprocessing import StandardScaler
from sklearn.manifold import TSNE

LABEL_NAMES = [
    "0: T-shirt/top",
    "1: Trouser",
    "2: Pullover",
    "3: Dress",
    "4: Coat",
    "5: Sandal",
    "6: Shirt",
    "7: Sneaker",
    "8: Bag",
    "9: Ankle boot",
]

# ---------------------------------------------------------
# STEP 1: Load the dataset
# ---------------------------------------------------------
print("zalando-research/fashionmnist")
fashion = fetch_openml("Fashion-MNIST", version=1, as_frame=False)

X = fashion.data
Y = fashion.target.astype(int)

# Subsample to 7,000 rows for faster t-SNE computation
# (Fashion-MNIST has 70k images; full t-SNE can take a few minutes)
sample_size = 7000
rng = np.random.default_rng(42)
indices = rng.choice(X.shape[0], size=sample_size, replace=False)
X_subset = X[indices]
Y_subset = Y[indices]

# ---------------------------------------------------------
# STEP 2: Scaling
# ---------------------------------------------------------
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X_subset)

# ---------------------------------------------------------
# STEP 3: Create and fit model
# ---------------------------------------------------------
print("Running t-SNE...")
model = TSNE(n_components=2, perplexity=30, random_state=42, max_iter=1000)
t_sne = model.fit_transform(X_scaled)

# ---------------------------------------------------------
# STEP 4: Create plot
# ---------------------------------------------------------
plt.figure(figsize=(10, 7))
scatter = plt.scatter(t_sne[:, 0], t_sne[:, 1], c=Y_subset, s=20, cmap="tab10", alpha=0.7)
plt.xlabel("First component")
plt.ylabel("Second component")
plt.title("t-SNE Algorithm - Fashion-MNIST Catalog Audit")

cbar = plt.colorbar(scatter, ticks=range(10))
cbar.ax.set_yticklabels(LABEL_NAMES)
cbar.set_label("Apparel Category")

plt.tight_layout()
plt.show()