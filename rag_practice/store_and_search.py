import chromadb

client = chromadb.PersistentClient(path="chroma_data")
collection = client.get_or_create_collection(name="mini_book")

chunks = [
    "Photosynthesis is how green leaves use sunlight to produce sugar.",
    "The cricket match ended in a draw after five days.",
    "Roots take water and minerals from the soil.",
    "The capital of France is Paris.",
]

collection.upsert(
    ids=["c1", "c2", "c3", "c4"],
    documents=chunks,
    metadatas=[{"page": 1}, {"page": 2}, {"page": 3}, {"page": 4}],
)

print("Chunks on the shelf:", collection.count())

results = collection.query(
    query_texts=["How do plants make food?"],
    n_results=3,
)

for text, meta, dist in zip(
    results["documents"][0],
    results["metadatas"][0],
    results["distances"][0],
):
    print("page", meta["page"], "| distance", round(dist, 2), "|", text)