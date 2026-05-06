from fastapi import FastAPI, UploadFile, File,Form
import os
import shutil
from parser import extract_resume
from screening import analyze

app=FastAPI()

@app.get('/home')
def home():
    return{
        "Message":"Resume Screening API Running"
    }

@app.post('/screen')
async def screen(resume: UploadFile=File(...),job_description: str =Form(...)):
    temp_path=resume.filename
    
    with open(temp_path,'wb') as buffer:
        shutil.copyfileobj(resume.file,buffer)
    
    resume_text=extract_resume(temp_path)
    result=analyze(resume_text,job_description)
    os.remove(temp_path)
    return{
        "Screening_result" : result
    }