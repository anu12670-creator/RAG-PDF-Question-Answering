
from pypdf import PdfReader
import re
import html

# Read PDF
pdf_path = "documents/pm_kisan_guidelines.pdf"

reader = PdfReader(pdf_path)

# Extract text from all pages
all_text = ""

for page in reader.pages:
    text = page.extract_text()

    if text:
        all_text += text + "\n"

# Clean extracted text
cleaned_text = html.unescape(all_text)

# Remove unnecessary line breaks and spaces
cleaned_text = re.sub(r'\s+', ' ', cleaned_text)

# Save cleaned text
with open("documents/cleaned_text.txt", "w", encoding="utf-8") as file:
    file.write(cleaned_text)

print("Text cleaning completed!")
print("Cleaned text saved successfully.")

print("\nSample cleaned text:\n")
print(cleaned_text[:1500])
