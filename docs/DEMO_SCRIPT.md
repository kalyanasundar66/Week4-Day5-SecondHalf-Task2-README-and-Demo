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
**Can it be wrong?** Yes. It can miss or misinterpret information. We compare the output with the source resume, validate structured fields, test failure cases and require human review.

**How do you stop bias?** No system can promise zero bias. We restrict matching to job-related evidence, avoid protected attributes, test across diverse formats and groups, monitor outcomes, and never use the score as the sole hiring decision.
