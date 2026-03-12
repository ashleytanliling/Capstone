import pytest
from unittest.mock import MagicMock, patch
from ml.resume_parser import ResumeParser
import os

def test_resume_parser_init(tmp_path):
    # Test initialization with a temporary skills file
    skills_file = tmp_path / "skills.txt"
    skills_file.write_text("Python\nSQL\nMachine Learning")
    
    parser = ResumeParser(skills_file=str(skills_file))
    assert "python" in parser.skills_list
    assert "sql" in parser.skills_list
    assert "machine learning" in parser.skills_list

def test_extract_skills():
    # Test skill extraction logic
    parser = ResumeParser()
    parser.skills_list = ["python", "sql", "machine learning"]
    
    text = "I know Python and SQL but not Java."
    skills = parser.extract_skills(text)
    
    assert "Python" in skills
    assert "Sql" in skills
    assert "Java" not in skills
    assert len(skills) == 2

@patch("pdfplumber.open")
def test_extract_text(mock_pdf_open):
    # Mock pdfplumber to return controlled text
    mock_pdf = MagicMock()
    mock_page = MagicMock()
    mock_page.extract_text.return_value = "Sample Resume Text"
    mock_pdf.pages = [mock_page]
    mock_pdf_open.return_value.__enter__.return_value = mock_pdf
    
    parser = ResumeParser()
    text = parser.extract_text("dummy.pdf")
    
    assert text == "Sample Resume Text"
    mock_pdf_open.assert_called_once_with("dummy.pdf")
