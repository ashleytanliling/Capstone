import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from google.cloud import bigquery

class JobRecommender:
    def __init__(self):
        # Load mart_job_vectors data from BigQuery for search
        client = bigquery.Client()
        query = """
        SELECT job_link, job_title, company, search_text
        FROM `dsaicapstone.capstone_dataset.mart_job_vectors`
        LIMIT 1000
        """
        self.df = client.query(query).to_dataframe()
        # Vectorize using the pre-computed search_text
        self.vectorizer = TfidfVectorizer(stop_words='english', max_features=5000)
        self.tfidf_matrix = self.vectorizer.fit_transform(self.df['search_text'].fillna(''))

    def recommend_jobs(self, user_resume_text, top_n=5):
        # Vectorize user input
        user_vector = self.vectorizer.transform([user_resume_text])
        # Compute cosine similarity
        similarities = cosine_similarity(user_vector, self.tfidf_matrix).flatten()
        # Get top N indices
        top_indices = similarities.argsort()[-top_n:][::-1]
        # Return results
        results = []
        for idx in top_indices:
            job = self.df.iloc[idx]
            results.append({
                'job_title': job['job_title'],
                'job_link': job['job_link'],
                'company': job.get('company', 'N/A'),
                'similarity_score': similarities[idx]
            })
        return results

# Example usage
if __name__ == "__main__":
    recommender = JobRecommender()
    sample_resume = "I am a data analyst with experience in Python, SQL, machine learning, and data visualization. I have a Bachelor's in Computer Science."
    recommendations = recommender.recommend_jobs(sample_resume)
    for rec in recommendations:
        print(f"Title: {rec['job_title']}, Score: {rec['similarity_score']:.2f}, Company: {rec['company']}")
