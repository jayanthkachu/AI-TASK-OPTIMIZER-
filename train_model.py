import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.ensemble import RandomForestClassifier
from sklearn.utils.class_weight import compute_class_weight
import numpy as np
import pickle

data = pd.read_csv("AI task optimizer/Data/mood_dataset.csv")

X = data["text"]
y = data["emotion"]

# Use TF-IDF instead of CountVectorizer (better for emotion detection)
vectorizer = TfidfVectorizer(max_features=100, lowercase=True, stop_words='english')
X_vec = vectorizer.fit_transform(X)

# Compute class weights to handle imbalanced data
class_weights = compute_class_weight('balanced', classes=np.unique(y), y=y)
class_weight_dict = {i: w for i, w in enumerate(np.unique(y), start=0)}
for idx, emotion in enumerate(np.unique(y)):
    class_weight_dict[emotion] = class_weights[idx]

# Use RandomForest with class weights for better handling of imbalanced data
model = RandomForestClassifier(
    n_estimators=100,
    max_depth=20,
    min_samples_split=2,
    class_weight='balanced',
    random_state=42
)

model.fit(X_vec, y)

try:
    with open("AI task optimizer/model/mood_model.pkl", "wb") as f:
        pickle.dump(model, f)
    with open("AI task optimizer/model/vectorizer.pkl", "wb") as f:
        pickle.dump(vectorizer, f)
    print("✓ Model trained and saved successfully")
    print(f"Model Type: {type(model).__name__}")
    print(f"Vectorizer Type: {type(vectorizer).__name__}")
    print(f"Classes: {model.classes_}")
except Exception as e:
    print(f"Error saving model: {e}")