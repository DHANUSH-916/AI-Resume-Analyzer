from flask import Flask, render_template, request, send_file, abort
from werkzeug.utils import secure_filename
import fitz
import os
import uuid

# Import RAG modules
from rag.text_splitter import split_resume_text
from rag.embeddings import generate_embeddings
from rag.vector_store import store_embeddings
from rag.retriever import retrieve_relevant_chunks
from rag.llm import generate_analysis

# Import Resume Matcher
from rag.matcher import calculate_match_score

# Import PDF Report Generator
from rag.pdf_report import generate_pdf_report


# ==========================================
# FLASK APPLICATION
# ==========================================

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"

app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# Temporary report storage
report_store = {}


# ==========================================
# CUSTOM ERROR PAGE
# ==========================================

def show_error(message, status_code):

    return render_template(
        "error.html",
        error_message=message,
        error_code=status_code
    ), status_code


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

    filepath = None

    try:

        # STEP 1: GET USER INPUT

        resume_file = request.files.get("resume")

        job_description = request.form.get(
            "job_description", ""
        ).strip()

        if not resume_file or resume_file.filename == "":

            return show_error("Please upload a resume PDF.", 400)

        if not resume_file.filename.lower().endswith(".pdf"):

            return show_error("Only PDF files are allowed.", 400)

        if not job_description:

            return show_error("Please enter a job description.", 400)

        # STEP 2: GENERATE UNIQUE RESUME ID

        resume_id = str(uuid.uuid4())

        # STEP 3: SAVE RESUME

        filename = secure_filename(resume_file.filename)

        filename = f"{resume_id}_{filename}"

        filepath = os.path.join(
            app.config["UPLOAD_FOLDER"],
            filename
        )

        resume_file.save(filepath)

        # STEP 4: EXTRACT PDF TEXT

        try:

            doc = fitz.open(filepath)

            resume_text = ""

            for page in doc:
                resume_text += page.get_text()

            doc.close()

        except Exception as e:

            print("PDF Extraction Error:", e)

            return show_error(
                "Unable to read the PDF. Please upload a valid PDF file.",
                400
            )

        if not resume_text.strip():

            return show_error(
                "No readable text found. Please upload a text-based PDF.",
                400
            )

        # STEP 5: TEXT CHUNKING

        chunks = split_resume_text(resume_text)

        if not chunks:

            return show_error(
                "Unable to extract meaningful resume content.",
                400
            )

        # STEP 6: GENERATE EMBEDDINGS

        embeddings = generate_embeddings(chunks)

        embedding_count = len(embeddings)

        if embedding_count == 0:

            return show_error(
                "Unable to generate resume embeddings.",
                500
            )

        embedding_dimensions = len(embeddings[0])

        # STEP 7: STORE IN CHROMADB

        stored_count = store_embeddings(
            chunks,
            embeddings,
            resume_id
        )

        # STEP 8: RAG RETRIEVAL

        retrieved_chunks = retrieve_relevant_chunks(
            job_description,
            resume_id,
            top_k=3
        )

        if not retrieved_chunks:

            return show_error(
                "Unable to retrieve relevant resume information.",
                500
            )

        # STEP 9: STRUCTURED AI ANALYSIS

        analysis_data = generate_analysis(
            job_description,
            retrieved_chunks
        )

        # STEP 10: RESUME MATCHING SCORE

        match_result = calculate_match_score(
            resume_text,
            job_description
        )

        match_score = match_result["score"]

        matched_skills = match_result["matched_skills"]

        missing_skills = match_result["missing_skills"]

        required_skills = match_result["required_skills"]

        skill_categories = match_result["skill_categories"]

        # STEP 11: CREATE REPORT ID

        report_id = str(uuid.uuid4())

        # Store report information temporarily
        report_store[report_id] = {
            "analysis_data": analysis_data,
            "match_score": match_result,
            "matched_skills": matched_skills,
            "missing_skills": missing_skills,
            "required_skills": required_skills,
            "skill_categories": skill_categories
        }

        # STEP 12: DISPLAY RESULTS

        return render_template(

            "result.html",

            resume_text=resume_text,

            job_description=job_description,

            chunks=chunks,

            embedding_count=embedding_count,

            embedding_dimensions=embedding_dimensions,

            stored_count=stored_count,

            retrieved_chunks=retrieved_chunks,

            analysis_data=analysis_data,

            match_score=match_score,

            matched_skills=matched_skills,

            missing_skills=missing_skills,

            required_skills=required_skills,

            skill_categories=skill_categories,

            report_id=report_id

        )

    except Exception as e:

        print("Unexpected Application Error:", e)

        return show_error(
            "Something went wrong. Please try again.",
            500
        )

    finally:

        # STEP 13: CLEANUP UPLOADED PDF

        if filepath and os.path.exists(filepath):

            try:

                os.remove(filepath)

            except OSError as e:

                print("File Cleanup Error:", e)


# ==========================================
# DOWNLOAD PDF REPORT
# ==========================================

@app.route("/download-report/<report_id>")
def download_report(report_id):

    report = report_store.get(report_id)

    if not report:

        abort(404)

    try:

        pdf_buffer = generate_pdf_report(

            analysis_data=report["analysis_data"],

            match_score=report["match_score"],

            matched_skills=report["matched_skills"],

            missing_skills=report["missing_skills"],

            required_skills=report["required_skills"],

            skill_categories=report["skill_categories"]

        )

        return send_file(

            pdf_buffer,

            mimetype="application/pdf",

            as_attachment=True,

            download_name="AI_Resume_Analysis_Report.pdf"

        )

    except Exception as e:

        print("PDF Generation Error:", e)

        return show_error(
            "Unable to generate the PDF report. Please try again.",
            500
        )


# ==========================================
# RUN APPLICATION
# ==========================================

if __name__ == "__main__":

    app.run(debug=True)