import chromadb
from rank_bm25 import BM25Okapi

client = chromadb.PersistentClient(path="chroma_data")
collection = client.get_collection(name="book")

data = collection.get()
ids = data["ids"]
docs = data["documents"]

question = "Who proposed the general equation for photosynthesis?"
must_contain = "van Niel"


def words(text):
    return text.lower().split()


bm25 = BM25Okapi([words(d) for d in docs])
scores = bm25.get_scores(words(question))
best_keyword = sorted(range(len(ids)), key=lambda i: scores[i], reverse=True)[:20]
keyword_order = [ids[i] for i in best_keyword]

vector = collection.query(query_texts=[question], n_results=20)
vector_order = vector["ids"][0]

points = {}
for order in [keyword_order, vector_order]:
    for rank, chunk_id in enumerate(order, start=1):
        points[chunk_id] = points.get(chunk_id, 0) + 1 / (60 + rank)

best = sorted(points, key=points.get, reverse=True)[:8]
lookup = dict(zip(ids, docs))

for rank, chunk_id in enumerate(best, start=1):
    text = lookup[chunk_id]
    mark = "<-- has van Niel" if must_contain.lower() in text.lower() else ""
    print(rank, "| points", round(points[chunk_id], 4), "|", text[:80].replace("\n", " "), mark)