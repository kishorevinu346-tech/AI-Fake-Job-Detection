
import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.ensemble import RandomForestClassifier
from sklearn.pipeline import Pipeline
from sklearn.metrics import accuracy_score, classification_report

# Load dataset
data = pd.read_csv("fake_job_postings.csv")

# Select useful columns
data = data[["title", "company_profile", "description",
             "requirements", "fraudulent"]]

# Handle missing values
data = data.fillna("")

# Combine job information
data["job_text"] = (
    data["title"] + " " +
    data["company_profile"] + " " +
    data["description"] + " " +
    data["requirements"]
)

X = data["job_text"]
y = data["fraudulent"].astype(int)

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

# Create ML model
model = Pipeline([
    ("tfidf", TfidfVectorizer(max_features=3000, stop_words="english")),
    ("classifier", RandomForestClassifier(
        n_estimators=100,
        max_depth=30,
        random_state=42,
        n_jobs=-1,
        class_weight="balanced"
    ))
])

# Train model
print("Training started...")
model.fit(X_train, y_train)

# Test modelpy train_model.py
predictions = model.predict(X_test)

accuracy = accuracy_score(y_test, predictions)

print("\nModel Training Completed!")
print("Accuracy:", round(accuracy * 100, 2), "%")
print("\nClassification Report:")
print(classification_report(y_test, predictions))

# Save model
joblib.dump(model, "fake_job_model.pkl")

print("\nModel saved successfully!")
