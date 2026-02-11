# Resume–Job Match Scoring Engine (HR Tech)

Scores resumes against job descriptions using:
- Sentence embeddings (SentenceTransformers)
- Applied cosine similarity on embedding vectors to compute resume–job match scores (0–100) for automated applicant screening.
- Implemented skill match and gap analysis to quantify job-required skill coverage (%), identify missing competencies, and generate actionable resume improvement recommendations.
- Recommendations to improve the resume ATS Score by 80%

## Run (CLI)
pip install -r requirements.txt
python -m spacy download en_core_web_sm

python app/run_single.py
python app/run_batch.py

## Run (UI)
streamlit run app/streamlit_app.py
