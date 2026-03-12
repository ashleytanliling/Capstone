import pytest
import pandas as pd
from unittest.mock import MagicMock, patch
from ml.skill_gap import SkillGapAnalyzer

@patch("ml.skill_gap.bigquery.Client")
def test_analyzer_init(mock_bq_client, mock_job_data):
    # Mock BigQuery response
    mock_query_job = MagicMock()
    mock_query_job.to_dataframe.return_value = mock_job_data
    mock_bq_client.return_value.query.return_value = mock_query_job
    
    analyzer = SkillGapAnalyzer()
    
    assert len(analyzer.df) == 2
    assert "skills_set" in analyzer.df.columns
    assert analyzer.df.iloc[0]['skills_set'] == {'Python', 'SQL', 'Machine Learning'}

@patch("ml.skill_gap.bigquery.Client")
def test_analyze_gap(mock_bq_client, mock_job_data):
    # Mock BigQuery response
    mock_query_job = MagicMock()
    mock_query_job.to_dataframe.return_value = mock_job_data
    mock_bq_client.return_value.query.return_value = mock_query_job
    
    analyzer = SkillGapAnalyzer()
    
    # Test gap analysis
    user_skills = ["Python", "SQL"]
    gap = analyzer.analyze_gap(user_skills, "Data Scientist")
    
    assert gap['match_percentage'] == (2/3) * 100
    assert "Machine Learning" in gap['missing_skills']
    assert set(gap['matched_skills']) == {"Python", "SQL"}

@patch("ml.skill_gap.bigquery.Client")
def test_analyze_gap_not_found(mock_bq_client, mock_job_data):
    mock_query_job = MagicMock()
    mock_query_job.to_dataframe.return_value = mock_job_data
    mock_bq_client.return_value.query.return_value = mock_query_job
    
    analyzer = SkillGapAnalyzer()
    gap = analyzer.analyze_gap([], "Astronaut")
    
    assert "error" in gap
    assert gap["error"] == "Dream job not found in dataset."
