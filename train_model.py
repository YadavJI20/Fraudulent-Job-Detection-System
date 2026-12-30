import pandas as pd
import joblib
import re

from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import accuracy_score, classification_report

# Load dataset
df = pd.read_csv("dataset/fake_job_detection_dataset.csv")

#  Combine useful columns
df['text'] = (
    df['title'].fillna('') + " " +
    df['company_name'].fillna('') + " " +
    df['location'].fillna('') + " " +
    df['description'].fillna('') + " " +
    df['requirements'].fillna('') + " " +
    df['benefits'].fillna('')
)

# Keep only required
df = df[['text', 'fraudulent']].dropna()

#  Balance dataset
real = df[df['fraudulent'] == 0]
fake = df[df['fraudulent'] == 1]

fake = fake.sample(min(len(fake), len(real)), random_state=42)
real = real.sample(len(fake), random_state=42)

df = pd.concat([real, fake])

# Shuffle
df = df.sample(frac=1, random_state=42)

# Clean text
def clean_text(text):
    text = text.lower()
    text = re.sub(r'[^a-zA-Z ]', ' ', text)
    return text

df['text'] = df['text'].apply(clean_text)

# Split
X = df['text']
y = df['fraudulent']

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

#  Vectorization (Powerful)
vectorizer = TfidfVectorizer(
    max_features=7000,
    ngram_range=(1,2),
    stop_words='english'
)

X_train_vec = vectorizer.fit_transform(X_train)
X_test_vec = vectorizer.transform(X_test)

#  Model (Best for text)
model = MultinomialNB()
model.fit(X_train_vec, y_train)

# Prediction
y_pred = model.predict(X_test_vec)

# Evaluation
print("Accuracy:", accuracy_score(y_test, y_pred))
print("\nClassification Report:\n", classification_report(y_test, y_pred))

# Save model
joblib.dump(model, "model/model.pkl")
joblib.dump(vectorizer, "model/vectorizer.pkl")

print("\n Model trained and saved successfully!")