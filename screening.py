import ollama 
from prompts import build_prompt

def analyze(resume_text,job_description):
    prompt=build_prompt(resume_text,job_description)
    response=ollama.chat(
        model='qwen2.5:3b-instruct',
        messages=[{
            'role':'user',
            'content':prompt
            }
        ]
    )
    return response["message"]['content']