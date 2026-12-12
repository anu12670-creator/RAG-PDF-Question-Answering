
from pypdf import PdfReader

pdf_path = "documents/pm_kisan_guidelines.pdf"

reader = PdfReader(pdf_path)

print("PDF successfully opened!")
print("Total pages:", len(reader.pages))

for page_number, page in enumerate(reader.pages):

    text = page.extract_text()

    print(f"\n========== PAGE {page_number + 1} ==========")

    if text:
        print(text[:1500])
    else:
        print("No readable text found.")
