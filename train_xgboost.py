import os
import sys

# Add project root to path
ROOT_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.append(ROOT_DIR)

# Set GCP Credentials if not already set
GCP_KEY_PATH = os.path.join(ROOT_DIR, "..", "dsaicapstone-d85bf7e785d6.json")
if os.path.exists(GCP_KEY_PATH):
    os.environ["GOOGLE_APPLICATION_CREDENTIALS"] = GCP_KEY_PATH
    print(f"Set GOOGLE_APPLICATION_CREDENTIALS to {GCP_KEY_PATH}")

from ml.level_classifier import JobLevelClassifier

def main():
    print("Starting XGBoost Model Training...")
    classifier = JobLevelClassifier()
    try:
        classifier.train()
        print("Success: Model trained and saved as ml/job_level_model.pkl")
    except Exception as e:
        print(f"Error during training: {e}")

if __name__ == "__main__":
    main()
