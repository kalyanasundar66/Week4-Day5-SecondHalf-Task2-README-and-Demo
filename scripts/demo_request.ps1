param(
    [string]$Resume = "examples/sample_resume.txt",
    [string]$JobDescription = "examples/job_description.txt"
)
$job = Get-Content $JobDescription -Raw
curl.exe -X POST "http://127.0.0.1:8000/analyze" `
  -F "file=@$Resume" `
  -F "job_description=$job"
