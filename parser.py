import pdfplumber

# pdf_path='HARISH_RESUME_II - Copy.pdf'

def extract_resume(pdf_path):
    text=""
    with pdfplumber.open(pdf_path)as pdf:
        for page in pdf.pages:
            content=page.extract_text()
            if content:
                text += content +"\n"
    return text