with open("notes.txt", "r", encoding="utf-8") as f:
    notes_text = f.read()

print(len(notes_text))
print(notes_text[:300])

from pypdf import PdfReader

reader = PdfReader("book.pdf")
print("Pages:", len(reader.pages))

pages = []
for number, page in enumerate(reader.pages, start=1):
    text = page.extract_text() or ""
    pages.append({"page": number, "text": text})

for item in pages[:3]:
    print("--- Page", item["page"], "---")
    print(item["text"][:300])

empty = [p["page"] for p in pages if not p["text"].strip()]
print("Pages with no text:", len(empty))

import json

with open("pages.json", "w", encoding="utf-8") as f:
    json.dump(pages, f, indent=4, ensure_ascii=False)