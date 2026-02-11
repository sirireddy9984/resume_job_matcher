import sys
from pathlib import Path
import streamlit as st

# ✅ Fix: add project root to Python path so imports like "from src..." work
PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))

from src.scorer import ResumeJobScorer
from src.text_utils import clean_text


def main():
    st.set_page_config(page_title="Resume–Job Match Scorer", layout="wide")
    st.title("Resume–Job Match Scoring Engine (HR Tech)")

    st.write(
        "Paste a resume and a job description, then click **Score Match** to get a match score and skill-gap explanation."
    )

    scorer = ResumeJobScorer()

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Resume")
        resume_text = st.text_area(
            "Paste resume text",
            height=320,
            placeholder="Paste resume text here..."
        )

    with col2:
        st.subheader("Job Description")
        job_text = st.text_area(
            "Paste job description text",
            height=320,
            placeholder="Paste job description here..."
        )

    if st.button("Score Match"):
        if not resume_text.strip() or not job_text.strip():
            st.warning("Please paste both resume text and job description text.")
            return

        result = scorer.score(clean_text(resume_text), clean_text(job_text))

        st.success(f"Score: {result['score_0_100']} / 100")

        m1, m2, m3 = st.columns(3)
        m1.metric("Embedding Similarity", f"{result['embedding_similarity']:.4f}")
        m2.metric("Skill Coverage", f"{result['skill_coverage']:.4f}")
        m3.metric("Missing Skills", str(len(result["missing_skills"])))

        st.divider()

        c1, c2 = st.columns(2)

        with c1:
            st.subheader("Matched Skills")
            if result.get("matched_skills"):
                for s in result["matched_skills"]:
                    st.write(f"✅ {s}")
            else:
                st.write("No matched skills found from the current skill bank.")

        with c2:
            st.subheader("Skill Gaps (Why the score is lower)")
            if result.get("missing_skills"):
                for s in result["missing_skills"]:
                    st.write(f"⚠️ {s}")
            else:
                st.write("No obvious gaps found ✅")

        # ✅ NEW: Recommendations section (uses result["recommendations"])
        st.divider()
        st.subheader("Recommendations")
        recs = result.get("recommendations", [])
        if recs:
            for r in recs:
                st.write(f"• {r}")
        else:
            st.write("No recommendations available. (No missing skills detected.)")


if __name__ == "__main__":
    main()
