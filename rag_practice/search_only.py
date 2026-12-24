import chromadb

client = chromadb.PersistentClient(path="chroma_data")
collection = client.get_collection(name="mini_book")

print("Chunks already on the shelf:", collection.count())

results = collection.query(
    query_texts=["Which game ended without a winner?"],
    n_results=3,
)

for text, meta in zip(results["documents"][0], results["metadatas"][0]):
    print("Page", meta["page"], ":", text)