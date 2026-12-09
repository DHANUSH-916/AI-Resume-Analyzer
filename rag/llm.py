import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError("GROQ_API_KEY is missing. Check your .env file.")

client = Groq(api_key=api_key)


def generate_analysis(job_description, retrieved_chunks):

    resume_context = "\n\n".join(retrieved_chunks)

    prompt = f"""
    You are an AI Resume Analyzer.

    Analyze the candidate's resume against the job description.

    JOB DESCRIPTION:
    {job_description}

    RESUME INFORMATION:
    {resume_context}

    Provide the analysis using these sections:

    1. Resume Summary
    2. Matching Skills
    3. Skills Not Found in Resume
    4. Resume Strengths
    5. Improvement Suggestions
    6. Overall Assessment

    Important instructions:
    - Only use the supplied resume information as evidence.
    - Do not invent skills or experience.
    - If a skill is not mentioned, say "Not found in the provided resume."
    - Do not assume that an unmentioned skill means the candidate lacks it.
    - Give practical suggestions.
    """

    response = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[
            {
                "role": "system",
                "content": "You are an expert resume analysis assistant."
            },
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    analysis = response.choices[0].message.content

    return analysis