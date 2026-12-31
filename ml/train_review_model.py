import os
import pandas as pd
import joblib
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    classification_report,
    confusion_matrix,
    precision_score,
    recall_score,
    f1_score,
    accuracy_score,
)
from sklearn.pipeline import Pipeline


DATASET_PATH = os.path.join('data', 'datasets', 'fake reviews dataset.csv')
MODEL_PATH = os.path.join('ml', 'review_trust_model.joblib')


def load_dataset():
    print(f"Loading dataset from: {DATASET_PATH}")
    df = pd.read_csv(DATASET_PATH)
    print(f"Total rows: {len(df)}")
    print(f"Columns: {df.columns.tolist()}")

    df = df.dropna(subset=['text_', 'label'])
    df['text_'] = df['text_'].astype(str)
    df['label'] = df['label'].astype(str).str.strip().str.upper()

    label_map = {'CG': 1, 'OR': 0}
    df['label'] = df['label'].map(label_map)
    df = df.dropna(subset=['label'])
    df['label'] = df['label'].astype(int)

    print(f"After cleaning: {len(df)} rows")
    print(f"Label distribution:\n{df['label'].value_counts()}")
    return df


def train_model(df):
    X = df['text_']
    y = df['label']

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )
    print(f"\nTrain size: {len(X_train)}, Test size: {len(X_test)}")

    pipeline = Pipeline([
        ('tfidf', TfidfVectorizer(max_features=5000, ngram_range=(1, 2), stop_words='english')),
        ('clf', LogisticRegression(max_iter=1000, class_weight='balanced')),
    ])

    print("\nTraining model...")
    pipeline.fit(X_train, y_train)

    y_pred = pipeline.predict(X_test)

    print("\n=== EVALUATION RESULTS ===")
    print(f"Accuracy:  {accuracy_score(y_test, y_pred):.4f}")
    print(f"Precision: {precision_score(y_test, y_pred):.4f}")
    print(f"Recall:    {recall_score(y_test, y_pred):.4f}")
    print(f"F1-score:  {f1_score(y_test, y_pred):.4f}")
    print("\nClassification Report:")
    print(classification_report(y_test, y_pred, target_names=['Genuine (OR)', 'Fake (CG)']))
    print("Confusion Matrix:")
    print(confusion_matrix(y_test, y_pred))

    return pipeline


def main():
    df = load_dataset()
    model = train_model(df)

    os.makedirs(os.path.dirname(MODEL_PATH), exist_ok=True)
    joblib.dump(model, MODEL_PATH)
    print(f"\nModel saved to: {MODEL_PATH}")


if __name__ == '__main__':
    main()