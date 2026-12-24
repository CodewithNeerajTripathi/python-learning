from fastembed import TextEmbedding

model = TextEmbedding()

texts = [
    "dog",
    "puppy",
    "car",
]

vectors = list(model.embed(texts))

print("Numbers per text:", len(vectors[0]))
print("dog   :", vectors[0][:5])
print("puppy :", vectors[1][:5])
print("car   :", vectors[2][:5])