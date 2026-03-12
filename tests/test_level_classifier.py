import pytest
import os
import pickle
import pandas as pd
from unittest.mock import MagicMock, patch
from ml.level_classifier import JobLevelClassifier

@pytest.fixture
def mock_classifier_data():
    return pd.DataFrame({
        'job_title': ['Senior Data Scientist', 'Junior Data Analyst', 'Lead Engineer'],
        'job_level': ['Senior', 'Junior', 'Lead']
    })

def test_classifier_init():
    classifier = JobLevelClassifier(model_path="test_model.pkl")
    assert classifier.model_path == "test_model.pkl"
    assert classifier.model is None

@patch("ml.level_classifier.bigquery.Client")
def test_train_and_predict(mock_bq_client, mock_classifier_data, tmp_path):
    model_path = tmp_path / "test_model.pkl"
    classifier = JobLevelClassifier(model_path=str(model_path))
    
    # Mock BigQuery response
    mock_query_job = MagicMock()
    mock_query_job.to_dataframe.return_value = mock_classifier_data
    mock_bq_client.return_value.query.return_value = mock_query_job
    
    # Train the model
    classifier.train()
    
    assert os.path.exists(model_path)
    assert classifier.model is not None
    
    # Predict
    level = classifier.predict("Senior Machine Learning Engineer")
    assert level in ['Senior', 'Junior', 'Lead']

def test_load_model_not_found(tmp_path):
    model_path = tmp_path / "non_existent.pkl"
    classifier = JobLevelClassifier(model_path=str(model_path))
    assert classifier.load_model() is False

def test_predict_without_model():
    classifier = JobLevelClassifier(model_path="non_existent.pkl")
    level = classifier.predict("Any Title")
    assert level == "Unknown (Model not trained)"
