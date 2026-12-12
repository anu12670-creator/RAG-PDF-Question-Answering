
from langchain_text_splitters import RecursiveCharacterTextSplitter

# Read cleaned text
with open("documents/cleaned_text.txt", "r", encoding="utf-8") as file:
    text = file.read()

# Create text splitter
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=50
)

# Divide text into chunks
chunks = text_splitter.split_text(text)

# Display results
print("Total chunks created:", len(chunks))

for i, chunk in enumerate(chunks):
    print(f"\n---------- CHUNK {i+1} ----------")
    print(chunk)

# Save chunks
with open("documents/chunks.txt", "w", encoding="utf-8") as file:
    for i, chunk in enumerate(chunks):
        file.write(f"\n--- CHUNK {i+1} ---\n")
        file.write(chunk + "\n")

print("\nAll chunks saved successfully!")
