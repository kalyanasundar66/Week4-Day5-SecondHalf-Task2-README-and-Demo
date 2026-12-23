# Five-minute demo speaking guide

## 0:00-0:30 - Introduction
"This is an AI Resume Analyzer prototype. It extracts resume information and compares job-related skills against a job description. It supports a human reviewer; it does not make hiring decisions."

## 0:30-1:00 - Architecture
"FastAPI receives and validates the file. PyMuPDF extracts PDF text, the extraction service structures the resume, Pydantic validates the response, and a matching prompt compares it with the job description."

## 1:00-2:00 - Successful upload
Open `/docs`, choose `POST /analyze`, upload `examples/sample_resume.txt`, and enter the job description.

## 2:00-3:00 - Explain output
Show candidate details, skills, education, match score, matched skills, missing skills, reasoning, token usage and estimated cost. Point out that the score is a model-generated indicator, not a probability.

## 3:00-4:00 - Failure case
Upload a `.docx` file or submit an empty TXT file. Explain the 415 or 400 response and why validation occurs before calling the model.

## 4:00-5:00 - Responsible use
Explain limitations, fairness risks, human review and data privacy.

## Trainer questions

**Can it be wrong?** Yes. The model can miss a skill, misread experience or give a questionable score. Pydantic checks the structure and score range, not whether the content is true. My tests mock Gemini, so they do not measure accuracy. A person must compare the result with the original resume.

**How do you stop bias?** I cannot stop it completely. I remove the candidate's name from the scoring prompt and tell the model to ignore protected characteristics. The extraction step still sees the full resume, and education or writing style can still hint at personal traits. I have not measured bias yet. Next I would score identical resumes with different names and backgrounds and compare the results.