import os
from google.cloud import bigquery

# Project Configuration
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.abspath(os.path.join(SCRIPT_DIR, ".."))
GCP_KEY_PATH = os.path.join(PROJECT_ROOT, "dsaicapstone-d85bf7e785d6.json")
SKILLS_FILE = os.path.join(PROJECT_ROOT, "ml", "skills_list.txt")

def update_skills_list():
    if os.path.exists(GCP_KEY_PATH):
        os.environ["GOOGLE_APPLICATION_CREDENTIALS"] = GCP_KEY_PATH

    client = bigquery.Client()
    
    # Optimized Query:
    # 1. Normalize (trim, lower, strip specific punctuation)
    # 2. Filter for length (short phrases < 4 words are likely skills)
    # 3. Filter for frequency (must appear at least 5 times to avoid noise)
    query = """
    WITH normalized_skills AS (
        SELECT 
            TRIM(LOWER(TRIM(skill_name)), '.,"\\' ') as clean_skill
        FROM `dsaicapstone.capstone_dataset.fact_job_skills`
        WHERE skill_name IS NOT NULL AND skill_name != ''
    )
    SELECT 
        clean_skill,
        COUNT(*) as freq
    FROM normalized_skills
    WHERE LENGTH(clean_skill) > 1
      AND ARRAY_LENGTH(SPLIT(clean_skill, ' ')) <= 3
    GROUP BY clean_skill
    HAVING freq >= 5
    ORDER BY clean_skill ASC
    """
    
    print("Fetching and filtering skills from BigQuery (Frequency Filter)...")
    try:
        query_job = client.query(query)
        skills = [row.clean_skill for row in query_job]
        
        print(f"Found {len(skills)} high-frequency unique skills.")
        
        with open(SKILLS_FILE, "w") as f:
            f.write("# Dynamic Optimized Skills from BigQuery (Frequency & Length Filtered)\n")
            for skill in skills:
                f.write(f"{skill.title()}\n")
        
        print(f"Successfully updated {SKILLS_FILE}")
    except Exception as e:
        print(f"Error fetching skills: {e}")

if __name__ == "__main__":
    update_skills_list()
