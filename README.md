# ResumeIQ – AI Resume Analyzer

## 1. Project Overview

ResumeIQ is an AI-powered resume analysis application that evaluates how well a candidate's resume matches a job description.

It helps candidates understand their suitability for a role by identifying matching skills, missing requirements, relevant experience, strengths, and areas for improvement.

**Live Demo:** https://resumeiq-a397.onrender.com/

**GitHub Repository:** https://github.com/Ajay-1234567/ResumeIQ

## 2. Problem Statement

Job seekers often struggle to understand whether their resumes meet the requirements of a particular job. Manually comparing resumes with job descriptions can be time-consuming.

ResumeIQ simplifies this process through AI-based resume analysis.

## 3. Key Features

- Upload resumes in PDF, DOCX, or TXT format.
- Paste a job description.
- Generate an overall match score from 0 to 100.
- Identify skills that match job requirements.
- Identify missing required and preferred skills.
- Distinguish missing information from unverified skills.
- Analyze relevant experience, projects, and education.
- Provide resume strengths and improvement suggestions.

## 4. Technology Stack

- Python
- FastAPI
- Adaption API
- Gemma 4 model (`gemma-4-26b-a4b-it`)
- HTML, CSS, and JavaScript
- PyPDF
- python-docx

## 5. Dataset Creation Using Adaption

**Dataset name:** `resume_matching_instructions`

**Dataset ID:** `b00442bc-f4b3-48b8-a825-69c2abe180ed`

**Dataset type:** Invented instruction dataset

**Number of examples:** 100

The synthetic dataset contains fictional resume and job-description examples covering different candidate experience levels and job categories, including software development, testing, design, marketing, data analysis, and customer support.

Each example contains a resume-to-job evaluation with a match score, matching skills, missing or weak skills, experience observations, strengths, and improvement suggestions.

### Data source and licensing

The dataset was generated using Adaption's Invent a Dataset functionality. The examples use fictional candidate information and synthetic job descriptions. No real candidate resumes were intentionally used as source data.

The dataset was obtained through the Adaption platform's export functionality. No separate original dataset file was available in the retrieved export. The exported file contains the enhanced prompt and completion columns.

No independent open-source dataset licence has been assigned to this generated dataset. Its use and redistribution are subject to the applicable Adaption platform terms.

### Dataset limitation

The project currently has an exported 100-row enhanced dataset. A separate original dataset file and a complete original-versus-enhanced row-level comparison were not recovered. The project does not claim that two identical CSV files represent different dataset versions.

## 6. Adaption Evaluation Results

| Metric | Result |
|---|---:|
| Dataset status | Succeeded |
| Dataset rows | 100 |
| Quality grade before | A |
| Quality grade after | A |
| Quality score before | 9.0 |
| Quality score after | 9.1 |
| Reported improvement | 1.1% |
| Average message quality after | 8.79/10 |
| Average completion quality after | 9.34/10 |
| Normalized diversity score | 0.447 |

The evaluation completed successfully on December 2, 2026.

**Evaluation limitation:** Adaption reported an overall improvement of 1.1%. However, detailed baseline metrics for message and completion quality were unavailable in the evaluation response. Therefore, metric-by-metric improvement has not been independently verified.

## 7. Application Workflow

1. The user uploads a resume.
2. The user provides a job description.
3. The application extracts resume text.
4. The resume and job description are sent to the Adaption API.
5. The AI evaluates the candidate's profile against job requirements.
6. ResumeIQ displays the match score, skill analysis, experience analysis, strengths, and recommendations.

## 8. Running the Project Locally

### Requirements

- Python 3.12 or compatible version
- Internet connection
- Adaption API key

### Installation

Create and activate a virtual environment:

```cmd
python -m venv venv
venv\Scripts\activate
```

Install the required packages:

```cmd
pip install fastapi uvicorn python-dotenv python-multipart pypdf python-docx adaption
```

Create a `.env` file in the project folder:

```env
ADAPTION_API_KEY=your_adaption_api_key
```

Do not publish your API key.

### Start the application

```cmd
python -m uvicorn main:app --reload
```

Open:

http://127.0.0.1:8000

## 9. Project Files

- `main.py` – FastAPI application and AI analysis logic.
- `static/index.html` – User interface.
- `dataset.csv` – Exported dataset containing 100 examples.
- `evaluation_report.json` – Adaption evaluation results.
- `save_evaluation.py` – Script used to retrieve and save evaluation results.
- `README.md` – Project documentation.
- `.env` – Private API key configuration; excluded from public repository.

## 10. Limitations

- Resume analysis depends on the quality and completeness of the uploaded resume and job description.
- AI-generated match scores are estimates, not guarantees of employment.
- The application does not independently verify candidate qualifications or employment history.
- The dataset contains synthetic examples and may not represent every real-world recruitment scenario.
- A separate original dataset file was not recovered from the Adaption export.
- Detailed before-and-after baseline metrics were unavailable.
- The Render free hosting service may sleep after inactivity and take time to wake up.
- Internet access is required to use the Adaption API.

## 11. Future Improvements

- Add more diverse resume and job-description examples.
- Improve evaluation using a manually reviewed test set.
- Add support for additional resume formats.
- Add downloadable resume analysis reports.
- Improve recommendations using feedback from real users.
- Recover and document separate original and enhanced datasets for a complete comparison.

## 12. Team

Individual project – Solo
