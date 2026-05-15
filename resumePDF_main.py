import pdfplumber
import os

# Testing pdfplumber to extract text from a PDF file
# with pdfplumber.open("pdf_test/Data_Science_Certification_Roadmap.pdf") as pdf:
#     first_page = pdf.pages[0]
#     text = first_page.extract_text()

# print(text)

resume_files = [f for f in os.listdir("Resume_PDFs")]
for file in resume_files:
    print(file)
