import chromadb

client = chromadb.PersistentClient(path="chroma_data")
collection = client.get_collection(name="book")
docs = collection.get()["documents"]

test_cards = [
    {"question": "Who proposed the general equation for photosynthesis?", "key": "van Niel", "kind": "name"},
    {"question": "Which scientists discovered that chlorophyll a absorbs one type of light?", "key": "Duysens", "kind": "name"},
    {"question": "What did Jean Senebier find out in 1796?", "key": "Senebier", "kind": "name"},
    {"question": "Which scientist is pictured working in his photosynthesis laboratory?", "key": "works in his photosynthesis laboratory", "kind": "name"},
    {"question": "What happened in 1779 in the history of photosynthesis?", "key": "1779", "kind": "number"},
    {"question": "What is plastoquinone?", "key": "plastoquinone", "kind": "term"},
    {"question": "Which organisms use sunlight to oxidize arsenite?", "key": "arsenite", "kind": "term"},
    {"question": "How do plants make food?", "key": "synthesize food directly", "kind": "meaning"},
    {"question": "Who won the cricket world cup in 2011?", "key": None, "kind": "trap"},
    {"question": "What is the capital of France?", "key": None, "kind": "trap"},
]

for card in test_cards:
    if card["key"] is None:
        print("TRAP  |", card["question"])
        continue
    count = sum(1 for d in docs if card["key"].lower() in d.lower())
    if count == 0:
        verdict = "BAD: key is not in the book"
    elif count > 3:
        verdict = "TOO COMMON"
    else:
        verdict = "good"
    print(count, "chunks |", verdict, "|", card["key"])