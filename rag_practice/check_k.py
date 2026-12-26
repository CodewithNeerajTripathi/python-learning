import chromadb

client = chromadb.PersistentClient(path="chroma_data")
collection = client.get_collection(name="book")

question = "Who proposed the general equation for photosynthesis?"
must_contain = "van Niel"

for k in [1, 2, 4, 8]:
    results = collection.query(query_texts=[question], n_results=k)
    texts = results["documents"][0]
    found = any(must_contain.lower() in t.lower() for t in texts)
    print("top-k =", k, "->", "FOUND" if found else "missing")

results = collection.query(query_texts=[question], n_results=8)
print()
for rank, (text, dist) in enumerate(zip(results["documents"][0], results["distances"][0]), start=1):
    mark = "<-- has van Niel" if must_contain.lower() in text.lower() else ""
    print(rank, "| distance", round(dist, 2), "|", text[:80].replace(" ", "_"), mark)