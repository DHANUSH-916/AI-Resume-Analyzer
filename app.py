from flask import Flask, render_template, request
from werkzeug.utils import secure_filename
import fitz
import os

# Import RAG modules
from rag.text_splitter import split_resume_text
from rag.embeddings import generate_embeddings
from rag.vector_store import store_embeddings
from rag.retriever import retrieve_relevant_chunks
from rag.llm import generate_analysis

# Import Resume Matcher
from rag.matcher import calculate_match_score


# ==========================================
# FLASK APPLICATION
# ==========================================

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"

app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

os.makedirs(UPLOAD_FOLDER, exist_ok=True)


# ==========================================
# HOME PAGE
# ==========================================

@app.route("/")
def home():

    return render_template("index.html")


# ==========================================
# RESUME ANALYSIS
# ==========================================

@app.route("/analyze", methods=["POST"])
def analyze():

    # Get uploaded resume
    resume_file = request.files.get("resume")

    # Get job description
    job_description = request.form.get("job_description", "").strip()

    # Validate inputs
    if not resume_file or resume_file.filename == "":
        return "Please upload a resume PDF."

    if not resume_file.filename.lower().endswith(".pdf"):
        return "Only PDF files are allowed."

    if not job_description:
        return "Please enter a job description."

    # Save uploaded resume
    filename = secure_filename(resume_file.filename)

    filepath = os.path.join(
        app.config["UPLOAD_FOLDER"],
        filename
    )

    resume_file.save(filepath)

    # ======================================
    # STEP 1: EXTRACT RESUME TEXT
    # ======================================

    doc = fitz.open(filepath)

    resume_text = ""

    for page in doc:

        resume_text += page.get_text()

    doc.close()

    if not resume_text.strip():
        return "No readable text found in the PDF. Please upload a text-based PDF."

    # ======================================
    # STEP 2: TEXT CHUNKING
    # ======================================

    chunks = split_resume_text(resume_text)

    # ======================================
    # STEP 3: GENERATE EMBEDDINGS
    # ======================================

    embeddings = generate_embeddings(chunks)

    embedding_count = len(embeddings)

    embedding_dimensions = (
        len(embeddings[0])
        if embedding_count > 0
        else 0
    )

    # ======================================
    # STEP 4: STORE IN CHROMADB
    # ======================================

    stored_count = store_embeddings(
        chunks,
        embeddings
    )

    # ======================================
    # STEP 5: RAG RETRIEVAL
    # ======================================

    retrieved_chunks = retrieve_relevant_chunks(
        job_description,
        top_k=3
    )

    # ======================================
    # STEP 6: GROQ LLM ANALYSIS
    # ======================================

    analysis = generate_analysis(
        job_description,
        retrieved_chunks
    )

    # ======================================
    # STEP 7: RESUME MATCHING SCORE
    # ======================================

    match_result = calculate_match_score(
        resume_text,
        job_description
    )

    match_score = match_result["score"]

    matched_skills = match_result["matched_skills"]

    missing_skills = match_result["missing_skills"]

    required_skills = match_result["required_skills"]

    # ======================================
    # STEP 8: SKILL CATEGORIZATION
    # ======================================

    skill_categories = match_result["skill_categories"]

    # ======================================
    # STEP 9: DISPLAY RESULTS
    # ======================================

    return render_template(

        "result.html",

        resume_text=resume_text,

        job_description=job_description,

        chunks=chunks,

        embedding_count=embedding_count,

        embedding_dimensions=embedding_dimensions,

        stored_count=stored_count,

        retrieved_chunks=retrieved_chunks,

        analysis=analysis,

        match_score=match_score,

        matched_skills=matched_skills,

        missing_skills=missing_skills,

        required_skills=required_skills,

        skill_categories=skill_categories

    )


# ==========================================
# RUN APPLICATION
# ==========================================

if __name__ == "__main__":

    app.run(debug=True)