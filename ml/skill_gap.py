import pandas as pd
from google.cloud import bigquery

class SkillGapAnalyzer:
    def __init__(self):
        # Load job metadata and skills from the star schema
        client = bigquery.Client()
        query = """
        SELECT 
            j.job_link, 
            j.job_title, 
            STRING_AGG(s.skill_name, ', ') as job_skills
        FROM `dsaicapstone.capstone_dataset.dim_job` j
        LEFT JOIN `dsaicapstone.capstone_dataset.fact_job_skills` s ON j.job_link = s.job_link
        GROUP BY 1, 2
        """
        self.df = client.query(query).to_dataframe()
        # Preprocess skills: split aggregated string into sets
        self.df['skills_set'] = self.df['job_skills'].fillna('').apply(lambda x: set(s.strip() for s in x.split(',') if s.strip()))

    def analyze_gap(self, user_skills, dream_job_title):
        # Find the job by title (exact match for simplicity; could use fuzzy matching)
        job_row = self.df[self.df['job_title'].str.lower() == dream_job_title.lower()]
        if job_row.empty:
            return {"error": "Dream job not found in dataset."}
        job = job_row.iloc[0]
        required_skills = job['skills_set']
        user_skills_set = set(user_skills)
        matched_skills = required_skills & user_skills_set
        missing_skills = required_skills - user_skills_set
        match_percentage = len(matched_skills) / len(required_skills) * 100 if required_skills else 0
        return {
            "job_title": job['job_title'],
            "matched_skills": list(matched_skills),
            "missing_skills": list(missing_skills),
            "match_percentage": match_percentage,
            "job_link": job['job_link']
        }

# Example usage
if __name__ == "__main__":
    analyzer = SkillGapAnalyzer()
    user_skills = ["Python", "SQL", "Machine Learning", "Data Visualization"]
    dream_job = "Data Analyst"
    gap = analyzer.analyze_gap(user_skills, dream_job)
    print(gap)
