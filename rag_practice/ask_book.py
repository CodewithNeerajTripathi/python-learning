import os
import chromadb
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

llm = Groq(api_key=os.getenv("GROQ_API_KEY"))

db = chromadb.PersistentClient(path="chroma_data")
collection = db.get_collection(name="book")

question = "How do plants make food?"

# 1. Retrieve
results = collection.query(query_texts=[question], n_results=4)
texts = results["documents"][0]
metas = results["metadatas"][0]
distances = results["distances"][0]
print("Distances:", [round(d, 2) for d in distances])

# 2. Augment
excerpts = ""
for text, meta in zip(texts, metas):
    excerpts = excerpts + "[page " + str(meta["page"]) + "] " + text + "\n\n"

prompt = f"""Answer the question using ONLY the excerpts below.
If the answer is not in the excerpts, say "I don't know".

EXCERPTS:
{excerpts}
QUESTION: {question}"""

# 3. Generate
response = llm.chat.completions.create(
    model="openai/gpt-oss-20b",
    messages=[{"role": "user", "content": prompt}],
    temperature=0,
)

print("ANSWER:")
print(response.choices[0].message.content)
print()
print("Pages used:", [m["page"] for m in metas])