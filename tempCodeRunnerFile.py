resume_files = [f for f in os.listdir("Resume_PDFs")]
# for file in resume_files:
#     with pdfplumber.open(f"Resume_PDFs/{file}") as pdf:
#         text = ""
#         for page in pdf.pages:
#             text = text + page.extract_text()
#         skill_portion= NLP_resume.skill_separation_section(text)
#         print(skill_portion)
#     break  