import pandas as pd
import xgboost as xgb
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.preprocessing import LabelEncoder
from google.cloud import bigquery
import os
import pickle

class JobLevelClassifier:
    def __init__(self, model_path="ml/job_level_model.pkl"):
        self.model_path = model_path
        self.vectorizer = TfidfVectorizer(max_features=1000, stop_words='english')
        self.label_encoder = LabelEncoder()
        self.model = None

    def fetch_training_data(self):
        client = bigquery.Client()
        query = """
        SELECT job_title, job_level
        FROM `dsaicapstone.capstone_dataset.dim_job`
        WHERE job_level IS NOT NULL AND job_level != ''
        """
        return client.query(query).to_dataframe()

    def train(self):
        df = self.fetch_training_data()
        if df.empty:
            print("No training data found in BigQuery.")
            return

        X = self.vectorizer.fit_transform(df['job_title'])
        y = self.label_encoder.fit_transform(df['job_level'])

        self.model = xgb.XGBClassifier()
        self.model.fit(X, y)

        # Save model and components
        with open(self.model_path, "wb") as f:
            pickle.dump({
                "model": self.model,
                "vectorizer": self.vectorizer,
                "label_encoder": self.label_encoder
            }, f)
        print(f"Model trained and saved to {self.model_path}")

    def load_model(self):
        if os.path.exists(self.model_path):
            with open(self.model_path, "rb") as f:
                data = pickle.load(f)
                self.model = data["model"]
                self.vectorizer = data["vectorizer"]
                self.label_encoder = data["label_encoder"]
            return True
        return False

    def predict(self, job_title):
        if not self.model and not self.load_model():
            return "Unknown (Model not trained)"
        
        X = self.vectorizer.transform([job_title])
        y_pred = self.model.predict(X)
        return self.label_encoder.inverse_transform(y_pred)[0]

if __name__ == "__main__":
    classifier = JobLevelClassifier()
    # To train: classifier.train()
    print("XGBoost Classifier Initialized.")
