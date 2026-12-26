import chromadb
from rank_bm25 import BM25Okapi

client = chromadb.PersistentClient(path="chroma_data")
collection = client.get_collection(name="book")

docs = collection.get()["documents"]

question = "Who proposed the general equation for photosynthesis?"
must_contain = "van Niel"


def words(text):
    return text.lower().split()


bm25 = BM25Okapi([words(d) for d in docs])
scores = bm25.get_scores(words(question))

ranked = sorted(zip(scores, docs), key=lambda pair: pair[0], reverse=True)

for rank, (score, text) in enumerate(ranked[:8], start=1):
    mark = "<-- has van Niel" if must_contain.lower() in text.lower() else ""
    print(rank, "| score", round(score, 1), "|", text[:80].replace(" ", "_"), mark)