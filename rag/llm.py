import os
import json
from groq import Groq
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError("GROQ_API_KEY is missing. Check your .env file.")

# Initialize Groq client
client = Groq(api_key=api_key)


# ==========================================
# AI RESUME ANALYSIS
# ==========================================

def generate_analysis(job_description, retrieved_chunks):

    resume_context = "\n\n".join(retrieved_chunks)

    # ======================================
    # CREATE AI PROMPT
    # ======================================

    prompt = f"""
    You are an expert AI Resume Analyzer and Career Advisor.

    Analyze the candidate's resume against the job description.

    JOB DESCRIPTION:
    {job_description}

    RESUME INFORMATION:
    {resume_context}

    Return the analysis in valid JSON format.

    Use exactly these keys:

    {{
        "resume_summary": "Short candidate profile overview",

        "resume_strengths": [
            "Strength 1",
            "Strength 2"
        ],

        "resume_weaknesses": [
            "Weakness 1",
            "Weakness 2"
        ],

        "matching_skills": [
            "Skill 1",
            "Skill 2"
        ],

        "skills_not_found": [
            "Skill 1",
            "Skill 2"
        ],

        "improvement_suggestions": [
            "Suggestion 1",
            "Suggestion 2"
        ],

        "overall_assessment": "Final candidate assessment"
    }}

    IMPORTANT INSTRUCTIONS:

    1. Resume Summary:
       Provide a short overview of the candidate.

    2. Resume Strengths:
       Identify relevant skills, projects and experience.

    3. Resume Weaknesses:
       Identify areas where the resume provides limited evidence.

    4. Matching Skills:
       List skills found in both the resume and job description.

    5. Skills Not Found:
       List job-related skills not identified in the resume.

    6. Improvement Suggestions:
       Provide practical recommendations to improve the resume.

    7. Overall Assessment:
       Give a balanced assessment of the candidate's alignment
       with the job.

    Additional rules:

    - Use only the supplied resume information as evidence.
    - Never invent skills or experience.
    - Do not assume an unmentioned skill means the candidate
      does not know it.
    - Keep the feedback professional and constructive.
    - Use simple and understandable language.
    - Return only valid JSON.
    - Do not include Markdown code fences.
    """

    # ======================================
    # GROQ API REQUEST
    # ======================================

    response = client.chat.completions.create(

        model="openai/gpt-oss-120b",

        messages=[
            {
                "role": "system",
                "content": (
                    "You are an expert AI Resume Analyzer. "
                    "Return accurate resume feedback in valid JSON format."
                )
            },
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    # ======================================
    # EXTRACT AI RESPONSE
    # ======================================

    analysis = response.choices[0].message.content

    # ======================================
    # CONVERT JSON STRING INTO PYTHON DICTIONARY
    # ======================================

    try:

        analysis_data = json.loads(analysis)

    except json.JSONDecodeError:

        # Handle responses containing Markdown code fences
        cleaned_analysis = analysis.strip()

        if cleaned_analysis.startswith("```"):

            cleaned_analysis = cleaned_analysis.replace(
                "```json", ""
            ).replace("```", "").strip()

        analysis_data = json.loads(cleaned_analysis)

    # ======================================
    # VALIDATE REQUIRED FIELDS
    # ======================================

    required_fields = [
        "resume_summary",
        "resume_strengths",
        "resume_weaknesses",
        "matching_skills",
        "skills_not_found",
        "improvement_suggestions",
        "overall_assessment"
    ]

    for field in required_fields:

        if field not in analysis_data:
            raise ValueError(
                f"Missing field in AI response: {field}"
            )

    return analysis_data