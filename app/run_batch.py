from pathlib import Path
import pandas as pd

from src.file_loader import load_text
from src.scorer import ResumeJobScorer

def main():
    job_path = "data/jobs/job1.txt"
    resumes_dir = Path("data/resumes")

    job_text = load_text(job_path)
    scorer = ResumeJobScorer()

    rows = []
    for resume_file in resumes_dir.glob("*"):
        if resume_file.suffix.lower() not in [".txt", ".pdf", ".docx"]:
            continue

        resume_text = load_text(str(resume_file))
        result = scorer.score(resume_text, job_text)

        rows.append({
            "resume_file": resume_file.name,
            "score_0_100": result["score_0_100"],
            "embedding_similarity": result["embedding_similarity"],
            "skill_coverage": result["skill_coverage"],
            "matched_skills": ", ".join(result["matched_skills"]),
            "missing_skills": ", ".join(result["missing_skills"]),
        })

    df = pd.DataFrame(rows).sort_values("score_0_100", ascending=False)
    print(df.to_string(index=False))

    Path("outputs").mkdir(exist_ok=True)
    out_path = Path("outputs/rankings.csv")
    df.to_csv(out_path, index=False)
    print(f"\nSaved: {out_path}")

if __name__ == "__main__":
    main()
