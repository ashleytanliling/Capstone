import os
import google.generativeai as genai
from dotenv import load_dotenv

# Load API key from .env file
load_dotenv()
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

class GeminiAdvisor:
    def __init__(self):
        if not GOOGLE_API_KEY:
            print("Warning: GOOGLE_API_KEY not found in environment.")
        genai.configure(api_key=GOOGLE_API_KEY)
        self.model = genai.GenerativeModel('gemini-flash-latest')

    def generate_learning_plan(self, missing_skills, job_title):
        """Generates a 30-day learning plan using Gemini."""
        if not missing_skills:
            return "You have all the required skills for this job! Great work."

        prompt = f"""
        I am applying for the position of {job_title}. 
        I am missing the following skills: {', '.join(missing_skills)}.
        
        Please generate a customized 30-day learning plan to bridge these gaps.
        Include specific topics to study each week and suggest at least 3 free online resources or courses.
        Format the response in easy-to-read Markdown.
        """
        
        try:
            response = self.model.generate_content(prompt)
            return response.text
        except Exception as e:
            return f"Error generating learning plan: {e}"

if __name__ == "__main__":
    advisor = GeminiAdvisor()
    # Example missing skills
    print("Gemini Advisor Initialized.")
