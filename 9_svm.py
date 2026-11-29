# Exercise 8.1: Enterprise SMS and Phishing Security Filter
# Task Type: Classification
# Business Problem: Convert raw text messages into high-dimensional TF-IDF vectors and train a LinearSVC classifier to quarantine spam and smishing attacks with near-zero false positives.
# Portfolio Value: Proves understanding of why Linear SVMs excel in sparse, ultra-high-dimensional NLP feature spaces.
# Dataset Name: SMS Spam Collection Dataset (Kaggle)
# Dataset Link: https://www.kaggle.com/datasets/uciml/sms-spam-collection-dataset

# ================================================================================
# Exercise 8.1: Enterprise SMS and Phishing Security Filter
# ================================================================================

# 1. Import libraries
import kagglehub
import pandas as pd
import matplotlib.pyplot as plt

from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.svm import LinearSVC

from sklearn.metrics import (
    accuracy_score,
    classification_report,
    ConfusionMatrixDisplay
)

# --------------------------------------------------
# 2. Download the Kaggle dataset
# --------------------------------------------------
print("Downloading dataset...")
path = kagglehub.dataset_download("uciml/sms-spam-collection-dataset")
print("Dataset downloaded successfully!")

# --------------------------------------------------
# 3. Load the CSV file
# --------------------------------------------------
# The UCI SMS Spam collection file on Kaggle is typically named 'spam.csv'
df = pd.read_csv(path + "/spam.csv", encoding="latin-1")

# Keep only the relevant columns (v1 as label, v2 as text message) and rename them
df = df.iloc[:, :2]
df.columns = ["label", "text"]

print("\nFirst five rows:")
print(df.head())

print("\nDataset shape:", df.shape)
print("\nColumns:", df.columns.tolist())

# --------------------------------------------------
# 4. Prepare and clean the dataset
# --------------------------------------------------
df = df.dropna(subset=["text", "label"]).copy()

# Ensure label field only has 'spam' or 'ham'
df["label"] = df["label"].str.strip().str.lower()
df = df[df["label"].isin(["spam", "ham"])]

X = df["text"]
y = df["label"]

print("\nMessage categories:")
print(y.value_counts())

# --------------------------------------------------
# 5. Split training and testing data
# --------------------------------------------------
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

print("\nTraining messages:", len(X_train))
print("Testing messages:", len(X_test))

# --------------------------------------------------
# 6. Create the Linear SVC model pipeline with TF-IDF
# --------------------------------------------------
# LinearSVC excels in sparse, high-dimensional text feature spaces
model = Pipeline(
    [
        ("tfidf", TfidfVectorizer(stop_words="english", ngram_range=(1, 2), max_features=20000)),
        ("svm", LinearSVC(random_state=42))
    ]
)

# --------------------------------------------------
# 7. Train the model
# --------------------------------------------------
print("\nTraining Linear SVC security filter model...")
model.fit(X_train, y_train)
print("Training completed!")

# --------------------------------------------------
# 8. Evaluate the model
# --------------------------------------------------
y_pred = model.predict(X_test)

accuracy = accuracy_score(y_test, y_pred)

print("\nModel Accuracy:", round(accuracy * 100, 2), "%")

print("\nClassification Report:")
print(classification_report(y_test, y_pred))

# --------------------------------------------------
# 9. Test new suspicious SMS and phishing messages
# --------------------------------------------------
new_messages = [
    "URGENT! Your bank account has been locked. Click here to verify your credentials immediately: http://fake-bank-login.com",
    "Hey, are we still meeting for lunch at 1 PM today?",
    "Congratulations! You've won a free $1,000 Walmart gift card. Text WIN to 88899 now!",
    "Hi mom, please call me back when you get a chance.",
    "Free entry to win a Tesla! Claim your prize now by clicking this secure link.",
    "Your package delivery failed due to incorrect address update info here: http://bit.ly/track-parcel"
]

predictions = model.predict(new_messages)

print("\nNew SMS / Phishing Security Predictions:")

for message, prediction in zip(new_messages, predictions):
    print("\nMessage:", message)
    print("Classification:", prediction.upper())