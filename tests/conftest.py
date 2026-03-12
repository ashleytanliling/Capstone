import pytest
import os
import pandas as pd

@pytest.fixture
def sample_resume_text():
    return """
    EXPERIENCE
    Senior Data Scientist at Tech Corp
    - Built machine learning models using Python and Scikit-learn.
    - Managed SQL databases and performed data visualization with Matplotlib.
    
    SKILLS
    Python, SQL, Machine Learning, Data Visualization, Leadership
    """

@pytest.fixture
def mock_job_data():
    return pd.DataFrame([
        {
            'job_link': 'http://example.com/job1',
            'job_title': 'Data Scientist',
            'company': 'Tech Corp',
            'search_text': 'Data Scientist Python SQL Machine Learning',
            'job_skills': 'Python, SQL, Machine Learning'
        },
        {
            'job_link': 'http://example.com/job2',
            'job_title': 'Data Analyst',
            'company': 'Data Inc',
            'search_text': 'Data Analyst SQL Statistics Tableau',
            'job_skills': 'SQL, Statistics, Tableau'
        }
    ])
