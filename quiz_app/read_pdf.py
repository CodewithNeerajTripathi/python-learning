from pypdf import PdfReader

reader = PdfReader("chapter.pdf")

print("Pages:", len(reader.pages))

text = ""
for page in reader.pages:
    text = text + page.extract_text()

print("Letters in the chapter:", len(text))
print(text[:500])