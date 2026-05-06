def build_prompt(resume_text,job_description):
    prompt=f"""
    your are a Expert HR recruiter.
    Analyze the candidate resume against the job description.
    return output is this form:
    Match Score: %
    Eligible : Yes or NO
    Matched Skills : 
    -
    Missing Skills :
    -
    Reason : 
    Explain why that candidate is suitable or not.
    
    Resume : {resume_text}
    Job Description : {job_description}
    Evaluate the candidate noe.
    
    """
    return prompt