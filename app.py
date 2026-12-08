from rag.text_splitter import split_resume_text
from flask import Flask, render_template, request
from werkzeug.utils import secure_filename
import fitz
import os

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

os.makedirs(UPLOAD_FOLDER, exist_ok=True)


@app.route('/')
def home():
    return render_template('index.html')


@app.route('/analyze', methods=['POST'])
def analyze():

    if 'resume' not in request.files:
        return "No resume uploaded"

    file = request.files['resume']

    job_description = request.form.get('job_description', '').strip()

    if file.filename == '':
        return "Please select a resume"

    if not file.filename.lower().endswith('.pdf'):
        return "Only PDF files are allowed"

    if not job_description:
        return "Please enter a job description"

    filename = secure_filename(file.filename)
    filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)

    file.save(filepath)

    # Extract text from PDF
    doc = fitz.open(filepath)

    resume_text = ""

    for page in doc:
        resume_text += page.get_text()

    doc.close()

    chunks = split_resume_text(resume_text)

    return render_template(
        'result.html',
        resume_text=resume_text,
        job_description=job_description,
        chunks=chunks
    )


if __name__ == '__main__':
    app.run(debug=True)