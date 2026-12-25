import json

with open("pages.json", "r", encoding="utf-8") as f:
    pages = json.load(f)


def make_chunks(pages, chunk_size=800, overlap=150):
    chunks = []
    for item in pages:
        text = item["text"]
        start = 0
        while start < len(text):
            piece = text[start:start + chunk_size]
            if piece.strip():
                chunks.append({"page": item["page"], "text": piece})
            start = start + chunk_size - overlap
    return chunks


chunks = make_chunks(pages)

print("Pages:", len(pages))
print("Chunks:", len(chunks))
print("First chunk (page", chunks[0]["page"], "):")
print(chunks[0]["text"])
print("-----")
print("Second chunk (page", chunks[1]["page"], "):")
print(chunks[1]["text"][:200])