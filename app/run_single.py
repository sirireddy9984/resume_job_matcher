from src.file_loader import load_text
from src.scorer import ResumeJobScorer

def main():
    resume_path = "data/resumes/resume1.txt"
    job_path = "data/jobs/job1.txt"

    resume_text = load_text(resume_path)
    job_text = load_text(job_path)

    scorer = ResumeJobScorer()
    result = scorer.score(resume_text, job_text)

    print("\n=== Resume vs Job Match Result ===")
    print(f"Score: {result['score_0_100']} / 100")
    print(f"Embedding similarity: {round(result['embedding_similarity'], 4)}")
    print(f"Skill coverage: {round(result['skill_coverage'], 4)}")

    print("\nMatched skills:")
    for s in result["matched_skills"]:
        print(f"  - {s}")

    print("\nMissing skills (gaps):")
    for s in result["missing_skills"]:
        print(f"  - {s}")

    print("\nRecommendations:")
    for r in result["recommendations"]:
        print(f"  - {r}")


if __name__ == "__main__":
    main()
