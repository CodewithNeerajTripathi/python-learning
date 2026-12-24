import math
from fastembed import TextEmbedding


def cosine(a, b):
    dot = 0
    for x, y in zip(a, b):
        dot = dot + x * y
    length_a = math.sqrt(sum(x * x for x in a))
    length_b = math.sqrt(sum(y * y for y in b))
    return dot / (length_a * length_b)


model = TextEmbedding()

chunks = [
    "Photosynthesis is how green leaves use sunlight to produce sugar.",
    "The cricket match ended in a draw after five days.",
    "Roots take water and minerals from the soil.",
    "The capital of France is Paris.",
]


question = "How do plants make food?"

chunk_vectors = list(model.embed(chunks))
question_vector = list(model.embed([question]))[0]

scores = []
for text, vector in zip(chunks, chunk_vectors):
    scores.append((cosine(question_vector, vector), text))

scores.sort(reverse=True)

for score, text in scores:
    print(round(score, 2), "-", text)