import pdfplumber
import os

class ResumeParser:
    def __init__(self, skills_file=None):
        self.skills_list = []
        if skills_file and os.path.exists(skills_file):
            with open(skills_file, 'r') as f:
                self.skills_list = [line.strip().lower() for line in f if line.strip()]

    def extract_text(self, pdf_path):
        """Extracts text from a PDF file."""
        text = ""
        try:
            with pdfplumber.open(pdf_path) as pdf:
                for page in pdf.pages:
                    text += page.extract_text() or ""
        except Exception as e:
            print(f"Error parsing PDF: {e}")
        return text

    def extract_skills(self, text):
        """Simple keyword-based skill extraction."""
        if not self.skills_list:
            return []
        
        found_skills = []
        lower_text = text.lower()
        for skill in self.skills_list:
            if skill in lower_text:
                found_skills.append(skill.capitalize())
        return list(set(found_skills))

if __name__ == "__main__":
    # Test with a dummy path or local pdf if exists
    parser = ResumeParser(skills_file="ml/skills_list.txt")
    print("Resume Parser Initialized.")
