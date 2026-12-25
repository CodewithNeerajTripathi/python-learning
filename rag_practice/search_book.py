import chromadb

client = chromadb.PersistentClient(path="chroma_data")
collection = client.get_collection(name="book")

question = "How do plants make food?"

results = collection.query(query_texts=[question], n_results=4)

for text, meta, dist in zip(
    results["documents"][0],
    results["metadatas"][0],
    results["distances"][0],
):
    print("page", meta["page"], "| distance", round(dist, 2))
    print(text[:200].replace("\n", " "))
    print("-----")