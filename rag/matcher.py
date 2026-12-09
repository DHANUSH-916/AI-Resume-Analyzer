import re


# ==========================================
# 1. TECHNICAL SKILL DATABASE
# ==========================================

SKILL_DATABASE = {

    # Programming Languages
    "python": ["python"],
    "java": ["java"],
    "javascript": ["javascript", "js"],
    "c": ["c programming"],
    "c++": ["c++"],
    "php": ["php"],
    "r": ["r programming"],

    # Frontend
    "html": ["html", "html5"],
    "css": ["css", "css3"],
    "react": ["react", "react.js", "reactjs"],
    "angular": ["angular"],
    "vue": ["vue", "vue.js"],
    "bootstrap": ["bootstrap"],
    "tailwind css": ["tailwind css", "tailwindcss"],
    "typescript": ["typescript"],

    # Backend
    "django": ["django"],
    "flask": ["flask"],
    "fastapi": ["fastapi"],
    "node.js": ["node.js", "nodejs"],
    "express.js": ["express.js", "expressjs"],
    "spring boot": ["spring boot"],
    "spring framework": ["spring framework"],
    "hibernate": ["hibernate"],
    "jdbc": ["jdbc"],
    "servlets": ["servlets"],
    "j2ee": ["j2ee"],
    "rest api": ["rest api", "restful api", "restful services"],
    "microservices": ["microservices"],

    # Databases
    "sql": ["sql"],
    "mysql": ["mysql", "my sql"],
    "mongodb": ["mongodb", "mongo db"],
    "postgresql": ["postgresql", "postgres"],
    "oracle": ["oracle database"],
    "sqlite": ["sqlite"],
    "redis": ["redis"],

    # Tools
    "git": ["git"],
    "github": ["github"],
    "docker": ["docker"],
    "aws": ["aws", "amazon web services"],
    "azure": ["azure", "microsoft azure"],
    "linux": ["linux"],
    "postman": ["postman"],
    "vscode": ["vscode", "visual studio code"],
    "jenkins": ["jenkins"],
    "kubernetes": ["kubernetes"],

    # Python Libraries
    "numpy": ["numpy"],
    "pandas": ["pandas"],
    "matplotlib": ["matplotlib"],
    "seaborn": ["seaborn"],
    "scikit-learn": ["scikit-learn", "sklearn"],
    "opencv": ["opencv"],
    "scipy": ["scipy"],
    "plotly": ["plotly"],
    "statsmodels": ["statsmodels"],

    # Data Analytics
    "excel": ["excel", "microsoft excel"],
    "power bi": ["power bi", "powerbi"],
    "tableau": ["tableau"],
    "data analysis": ["data analysis"],
    "data analytics": ["data analytics"],
    "data visualization": ["data visualization"],
    "statistics": ["statistics", "statistical analysis"],
    "etl": ["etl", "extract transform load"],

    # Data Science
    "data science": ["data science"],
    "data preprocessing": ["data preprocessing", "data cleaning"],
    "exploratory data analysis": ["exploratory data analysis", "eda"],
    "feature engineering": ["feature engineering"],
    "feature selection": ["feature selection"],
    "hypothesis testing": ["hypothesis testing"],
    "regression analysis": ["regression analysis"],
    "classification": ["classification"],
    "clustering": ["clustering"],
    "time series analysis": ["time series analysis"],
    "predictive modeling": ["predictive modeling", "predictive modelling"],
    "probability": ["probability"],
    "linear algebra": ["linear algebra"],
    "jupyter notebook": ["jupyter notebook", "jupyter"],
    "data mining": ["data mining"],
    "big data": ["big data"],
    "spark": ["apache spark", "spark"],
    "pyspark": ["pyspark"],

    # AI and Machine Learning
    "artificial intelligence": ["artificial intelligence", "ai"],
    "machine learning": ["machine learning", "ml"],
    "deep learning": ["deep learning"],
    "natural language processing": ["natural language processing", "nlp"],
    "computer vision": ["computer vision"],
    "tensorflow": ["tensorflow"],
    "pytorch": ["pytorch"],
    "keras": ["keras"],
    "xgboost": ["xgboost"],
    "lightgbm": ["lightgbm"],

    # Generative AI
    "generative ai": ["generative ai", "genai", "gen ai"],
    "large language models": ["large language models", "llm", "llms"],
    "rag": ["rag", "retrieval augmented generation", "retrieval-augmented generation"],
    "langchain": ["langchain"],
    "chromadb": ["chromadb", "chroma db"],
    "sentence transformers": ["sentence transformers"],
    "prompt engineering": ["prompt engineering"],
    "vector databases": ["vector databases", "vector database"],
    "hugging face": ["hugging face", "huggingface"],

    # Software Development Concepts
    "oops": ["oops", "object oriented programming", "object-oriented programming"],
    "data structures": ["data structures"],
    "algorithms": ["algorithms"],
    "dbms": ["dbms", "database management system"],
    "operating systems": ["operating systems"],
    "computer networks": ["computer networks"],
    "agile": ["agile methodology"],
    "unit testing": ["unit testing"],
    "api development": ["api development"]
}


# ==========================================
# 2. SKILL CATEGORY MAPPING
# ==========================================

SKILL_CATEGORIES = {

    "Programming Languages": [
        "python", "java", "javascript", "c", "c++", "php", "r"
    ],

    "Frontend Development": [
        "html", "css", "react", "angular", "vue",
        "bootstrap", "tailwind css", "typescript"
    ],

    "Backend Development": [
        "django", "flask", "fastapi", "node.js",
        "express.js", "spring boot", "spring framework",
        "hibernate", "jdbc", "servlets", "j2ee",
        "rest api", "microservices"
    ],

    "Databases": [
        "sql", "mysql", "mongodb", "postgresql",
        "oracle", "sqlite", "redis"
    ],

    "Tools and Platforms": [
        "git", "github", "docker", "aws", "azure",
        "linux", "postman", "vscode", "jenkins", "kubernetes"
    ],

    "Python Libraries": [
        "numpy", "pandas", "matplotlib", "seaborn",
        "scikit-learn", "opencv", "scipy", "plotly",
        "statsmodels"
    ],

    "Data Analytics": [
        "excel", "power bi", "tableau", "data analysis",
        "data analytics", "data visualization",
        "statistics", "etl"
    ],

    "Data Science": [
        "data science", "data preprocessing",
        "exploratory data analysis", "feature engineering",
        "feature selection", "hypothesis testing",
        "regression analysis", "classification",
        "clustering", "time series analysis",
        "predictive modeling", "probability",
        "linear algebra", "jupyter notebook",
        "data mining", "big data", "spark", "pyspark"
    ],

    "AI and Machine Learning": [
        "artificial intelligence", "machine learning",
        "deep learning", "natural language processing",
        "computer vision", "tensorflow", "pytorch",
        "keras", "xgboost", "lightgbm"
    ],

    "Generative AI": [
        "generative ai", "large language models",
        "rag", "langchain", "chromadb",
        "sentence transformers", "prompt engineering",
        "vector databases", "hugging face"
    ],

    "Software Development Concepts": [
        "oops", "data structures", "algorithms",
        "dbms", "operating systems", "computer networks",
        "agile", "unit testing", "api development"
    ]
}


# ==========================================
# 3. SKILL DETECTION
# ==========================================

def contains_skill(text, aliases):

    for alias in aliases:

        pattern = (
            r"(?<![a-z0-9])"
            + re.escape(alias)
            + r"(?![a-z0-9])"
        )

        if re.search(pattern, text):
            return True

    return False


# ==========================================
# 4. MATCHING AND CATEGORIZATION
# ==========================================

def calculate_match_score(resume_text, job_description):

    resume_text = resume_text.lower()
    job_description = job_description.lower()

    required_skills = []
    matched_skills = []

    # Detect required and matching skills
    for skill, aliases in SKILL_DATABASE.items():

        if contains_skill(job_description, aliases):

            required_skills.append(skill)

            if contains_skill(resume_text, aliases):
                matched_skills.append(skill)

    # Identify missing skills
    missing_skills = [
        skill for skill in required_skills
        if skill not in matched_skills
    ]

    # Calculate overall score
    if len(required_skills) == 0:
        score = 0
    else:
        score = (
            len(matched_skills) / len(required_skills)
        ) * 100

    # ======================================
    # AUTOMATIC SKILL CATEGORIZATION
    # ======================================

    skill_categories = {}

    for category, skills in SKILL_CATEGORIES.items():

        category_required = [
            skill for skill in required_skills
            if skill in skills
        ]

        category_matched = [
            skill for skill in matched_skills
            if skill in skills
        ]

        category_missing = [
            skill for skill in missing_skills
            if skill in skills
        ]

        # Include only categories containing required skills
        if category_required:

            if category_required:
                category_score = (
                    len(category_matched) /
                    len(category_required)
                ) * 100
            else:
                category_score = 0

            skill_categories[category] = {

                "required": category_required,

                "matched": category_matched,

                "missing": category_missing,

                "score": round(category_score, 2)
            }

    return {

        "score": round(score, 2),

        "required_skills": required_skills,

        "matched_skills": matched_skills,

        "missing_skills": missing_skills,

        "skill_categories": skill_categories
    }