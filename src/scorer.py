from sklearn.metrics.pairwise import cosine_similarity

from src.text_utils import clean_text
from src.skills import extract_skills, skill_gap, recommendations
from src.embedder import Embedder

class ResumeJobScorer:
    def __init__(self, model_name: str = "all-MiniLM-L6-v2"):
        self.embedder = Embedder(model_name=model_name)

    def score(self, resume_text: str, job_text: str) -> dict:
        r = clean_text(resume_text)
        j = clean_text(job_text)

        embeddings = self.embedder.embed([r, j])
        sim = cosine_similarity([embeddings[0]], [embeddings[1]])[0][0]  # 0..1

        # Skill explainability
        resume_skills = extract_skills(r)
        job_skills = extract_skills(j)
        gaps = skill_gap(job_skills, resume_skills)
        recs = recommendations(gaps["missing"])

        # Blend score: embeddings score + skill coverage
        # You can tune weights.
        final_score = (0.75 * sim) + (0.25 * gaps["coverage"])

        return {
            "embedding_similarity": float(sim),
            "skill_coverage": float(gaps["coverage"]),
            "score_0_100": round(final_score * 100, 2),
            "matched_skills": gaps["matched"],
            "missing_skills": gaps["missing"],
            "recommendations": recs,

        }
