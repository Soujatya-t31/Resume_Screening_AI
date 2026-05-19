import pdfplumber
import os
import NLP_portion as nlp
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


#Enter job skills description
skills_needed = input("Enter the job skills description: ")
skill_tokens = nlp.nlp_func(skills_needed)

#traversing through all resumes
resume_files = [f for f in os.listdir("Resume_PDFs")]
for file in resume_files:
    with pdfplumber.open(f"Resume_PDFs/{file}") as pdf:
        text = ""
        for page in pdf.pages:
            text = text + page.extract_text()

        filtered_skills = nlp.nlp_func(text) #basic NLP processing
        candidate_skills = []
        candidate_missing_skills = []

        for skill in skill_tokens:
            if skill in filtered_skills:
               pass
            else:
                candidate_missing_skills.append(skill)

        #Generating ATS score using cosine similarity
        req_skills = " ".join(skill_tokens)
        cand_skills = " ".join(candidate_skills)
        vectorizer = TfidfVectorizer()
        vectors = vectorizer.fit_transform([req_skills, cand_skills])
        cosine_sim = cosine_similarity(vectors[0:1], vectors[1:2])

        print(f"Match/ATS score for {file}: {cosine_sim[0][0]:.2f}%")
        print(f"Missing skills in {file}: {candidate_missing_skills}") 
        

    break
  
