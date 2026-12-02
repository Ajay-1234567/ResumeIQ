
import os
import io
import json

from dotenv import load_dotenv
from adaption import Adaption
from fastapi import FastAPI, UploadFile, File, Form, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pypdf import PdfReader
from docx import Document

# Load environment variables
load_dotenv()

API_KEY = os.getenv("ADAPTION_API_KEY")

client = Adaption(api_key=API_KEY) if API_KEY else None

app = FastAPI(title="ResumeIQ - AI Resume Analyzer")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.mount("/static", StaticFiles(directory="static"), name="static")

MODEL = "gemma-4-26b-a4b-it"


@app.get("/")
def home():
    return FileResponse("static/index.html")


def extract_resume_text(filename, content):
    extension = filename.lower().split(".")[-1]

    try:
        if extension == "pdf":
            reader = PdfReader(io.BytesIO(content))
            text = "\n".join(
                page.extract_text() or ""
                for page in reader.pages
            )

        elif extension == "docx":
            document = Document(io.BytesIO(content))
            text = "\n".join(
                paragraph.text
                for paragraph in document.paragraphs
            )

        elif extension == "txt":
            text = content.decode("utf-8", errors="replace")

        else:
            raise HTTPException(
                status_code=400,
                detail="Upload a PDF, DOCX or TXT file."
            )

        if not text.strip():
            raise HTTPException(
                status_code=400,
                detail="No readable text found in this resume."
            )

        return text[:20000]

    except HTTPException:
        raise

    except Exception:
        raise HTTPException(
            status_code=400,
            detail="Could not read this file. Try another document."
        )


@app.post("/analyze")
async def analyze_resume(
    resume: UploadFile = File(...),
    job_description: str = Form(...)
):
    if not API_KEY or client is None:
        raise HTTPException(
            status_code=500,
            detail="Adaption API key is missing. Check your .env file."
        )

    if not job_description.strip():
        raise HTTPException(
            status_code=400,
            detail="Enter a job description."
        )

    if not resume.filename:
        raise HTTPException(
            status_code=400,
            detail="Please upload a resume."
        )

    content = await resume.read()

    if len(content) > 5 * 1024 * 1024:
        raise HTTPException(
            status_code=400,
            detail="Maximum file size is 5 MB."
        )

    resume_text = extract_resume_text(
        resume.filename,
        content
    )

    # AI analysis prompt
    prompt = f"""
You are an objective AI resume analysis assistant.

Compare the candidate's resume with the job description.
Evaluate only job-related qualifications.

IMPORTANT RULES:
- Never use age, gender, religion, caste, ethnicity,
  disability or other protected personal characteristics.
- Never invent skills, qualifications, projects or experience.
- A skill not mentioned in the resume is NOT proof that
  the candidate does not have that skill.
- Use resume evidence to support matched skills.
- Separate required skills from preferred skills.
- Distinguish missing skills from unmentioned skills.
- Give consistent scores using the scoring framework.

SCORING FRAMEWORK (TOTAL 100):

1. Required skills: maximum 35 points.
2. Relevant experience and projects: maximum 25 points.
3. Education and qualifications: maximum 15 points.
4. Job responsibility alignment: maximum 15 points.
5. Resume evidence and clarity: maximum 10 points.

The final match_score MUST equal the sum of all
five category scores.

Return ONLY valid JSON using this exact structure:

{{
  "match_score": 0,
  "fit_label": "Low Match",
  "summary": "Short explanation of the result",

  "score_breakdown": {{
    "required_skills": {{
      "score": 0,
      "max_score": 35,
      "reason": "Explanation"
    }},
    "experience_projects": {{
      "score": 0,
      "max_score": 25,
      "reason": "Explanation"
    }},
    "education": {{
      "score": 0,
      "max_score": 15,
      "reason": "Explanation"
    }},
    "responsibilities": {{
      "score": 0,
      "max_score": 15,
      "reason": "Explanation"
    }},
    "resume_evidence": {{
      "score": 0,
      "max_score": 10,
      "reason": "Explanation"
    }}
  }},

  "matched_skills": [
    {{
      "skill": "Skill name",
      "evidence": "Short exact quote or resume section reference"
    }}
  ],

  "missing_required_skills": [],
  "missing_preferred_skills": [],
  "unverified_or_unmentioned_skills": [],

  "strengths": [],
  "improvements": [],
  "experience_analysis": "Explanation",
  "education_analysis": "Explanation"
}}

FIT LABELS:
80-100: Strong Match
60-79: Potential Match
40-59: Stretch Match
0-39: Low Match

Every category score must be a whole number within
its allowed maximum.

Do not include Markdown or code fences around the JSON.

RESUME:
{resume_text}

JOB DESCRIPTION:
{job_description}
"""

    try:
        response = client.responses.create(
            model=MODEL,
            input=prompt
        )

        result_text = response.output_text.strip()

        # Remove possible Markdown code fences
        result_text = result_text.replace(
            "```json", ""
        ).replace("```", "").strip()

        result = json.loads(result_text)

        # Validate score breakdown
        breakdown = result["score_breakdown"]

        category_limits = {
            "required_skills": 35,
            "experience_projects": 25,
            "education": 15,
            "responsibilities": 15,
            "resume_evidence": 10
        }

        total = 0

        for category, maximum in category_limits.items():
            category_data = breakdown[category]
            category_score = int(category_data["score"])

            # Keep score within category maximum
            category_score = max(
                0,
                min(category_score, maximum)
            )

            category_data["score"] = category_score
            category_data["max_score"] = maximum

            total += category_score

        # Calculate final score
        result["match_score"] = total

        # Determine fit label
        if total >= 80:
            result["fit_label"] = "Strong Match"
        elif total >= 60:
            result["fit_label"] = "Potential Match"
        elif total >= 40:
            result["fit_label"] = "Stretch Match"
        else:
            result["fit_label"] = "Low Match"

        return result

    except json.JSONDecodeError:
        raise HTTPException(
            status_code=502,
            detail="AI returned invalid JSON. Please try again."
        )

    except (KeyError, TypeError, ValueError) as error:
        raise HTTPException(
            status_code=502,
            detail=f"AI returned an invalid analysis: {str(error)}"
        )

    except Exception as error:
        raise HTTPException(
            status_code=502,
            detail=f"Resume analysis failed: {str(error)[:300]}"
        )
