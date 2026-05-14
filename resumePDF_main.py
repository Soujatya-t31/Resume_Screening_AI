import pdfplumber

with pdfplumber.open("pdf_test/Data_Science_Certification_Roadmap.pdf") as pdf:
    first_page = pdf.pages[0]
    text = first_page.extract_text()

print(text)