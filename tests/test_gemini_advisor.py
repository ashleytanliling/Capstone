import pytest
from unittest.mock import MagicMock, patch
from ml.gemini_advisor import GeminiAdvisor

@patch("ml.gemini_advisor.genai.GenerativeModel")
@patch("ml.gemini_advisor.genai.configure")
def test_advisor_init(mock_configure, mock_model):
    advisor = GeminiAdvisor()
    mock_configure.assert_called_once()
    mock_model.assert_called_once_with('gemini-flash-latest')

@patch("ml.gemini_advisor.genai.GenerativeModel")
@patch("ml.gemini_advisor.genai.configure")
def test_generate_learning_plan_success(mock_configure, mock_model_class):
    # Setup mock model and response
    mock_model = MagicMock()
    mock_model_class.return_value = mock_model
    mock_response = MagicMock()
    mock_response.text = "Sample Learning Plan"
    mock_model.generate_content.return_value = mock_response
    
    advisor = GeminiAdvisor()
    plan = advisor.generate_learning_plan(["Python", "SQL"], "Data Scientist")
    
    assert plan == "Sample Learning Plan"
    mock_model.generate_content.assert_called_once()

@patch("ml.gemini_advisor.genai.GenerativeModel")
@patch("ml.gemini_advisor.genai.configure")
def test_generate_learning_plan_no_missing_skills(mock_configure, mock_model):
    advisor = GeminiAdvisor()
    plan = advisor.generate_learning_plan([], "Data Scientist")
    assert "all the required skills" in plan

@patch("ml.gemini_advisor.genai.GenerativeModel")
@patch("ml.gemini_advisor.genai.configure")
def test_generate_learning_plan_error(mock_configure, mock_model_class):
    mock_model = MagicMock()
    mock_model_class.return_value = mock_model
    mock_model.generate_content.side_effect = Exception("API Error")
    
    advisor = GeminiAdvisor()
    plan = advisor.generate_learning_plan(["Python"], "Data Scientist")
    
    assert "Error generating learning plan" in plan
    assert "API Error" in plan
