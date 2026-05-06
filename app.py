from parser import extract_resume
from screening import analyze

resume_path='HARISH_RESUME_II - Copy.pdf'

with open('JD.txt','r')as f:
    job_description=f.read()

resume_text=extract_resume(resume_path)

result=analyze(resume_text,job_description)

print("\n-----Screening Result -----\n")
print(result)