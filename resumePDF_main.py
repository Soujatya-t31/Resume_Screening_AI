import pdfplumber
import os
from nltk.tokenize import word_tokenize 
from nltk.corpus import stopwords


#Enter job skills description
skills_needed = input("Enter the job skills description: ")
skill_tokens = word_tokenize(skills_needed)
print(skill_tokens)

resume_files = [f for f in os.listdir("Resume_PDFs")]
for file in resume_files:
    with pdfplumber.open(f"Resume_PDFs/{file}") as pdf:
        text = ""
        for page in pdf.pages:
            text = text + page.extract_text()

        text = text.lower()
        text = word_tokenize(text)

        stop_words = set(stopwords.words("english"))
        filtered = [w for w in text if w not in stop_words]

        candidate_skills = []
        for skill in skill_tokens:
            if skill in filtered:
               candidate_skills.append(skill)
        print(f"Candidate skills in {file}: {candidate_skills}") 
    break  
