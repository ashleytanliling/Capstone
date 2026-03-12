import pytest
import pandas as pd
from unittest.mock import MagicMock, patch
from ml.recommendation import JobRecommender

@patch("ml.recommendation.bigquery.Client")
def test_recommender_init(mock_bq_client, mock_job_data):
    # Mock BigQuery response for initialization
    mock_query_job = MagicMock()
    mock_query_job.to_dataframe.return_value = mock_job_data
    mock_bq_client.return_value.query.return_value = mock_query_job
    
    recommender = JobRecommender()
    
    assert len(recommender.df) == 2
    assert recommender.tfidf_matrix.shape[0] == 2
    mock_bq_client.return_value.query.assert_called_once()

@patch("ml.recommendation.bigquery.Client")
def test_recommend_jobs(mock_bq_client, mock_job_data):
    # Mock BigQuery response
    mock_query_job = MagicMock()
    mock_query_job.to_dataframe.return_value = mock_job_data
    mock_bq_client.return_value.query.return_value = mock_query_job
    
    recommender = JobRecommender()
    
    # Test recommendation
    results = recommender.recommend_jobs("Looking for Data Scientist role with Python and SQL", top_n=1)
    
    assert len(results) == 1
    assert results[0]['job_title'] == 'Data Scientist'
    assert results[0]['similarity_score'] > 0
