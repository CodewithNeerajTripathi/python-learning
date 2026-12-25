import json
import chromadb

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

client = chromadb.PersistentClient(path="chroma_data")
collection = client.get_or_create_collection(name="book")

collection.upsert(
    ids=["chunk" + str(i) for i in range(len(chunks))],
    documents=[c["text"] for c in chunks],
    metadatas=[{"page": c["page"]} for c in chunks],
)

print("Chunks on the shelf:", collection.count())