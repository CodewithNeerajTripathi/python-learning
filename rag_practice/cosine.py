import math


def cosine(a, b):
    dot = 0
    for x, y in zip(a, b):
        dot = dot + x * y

    length_a = 0
    for x in a:
        length_a = length_a + x * x
    length_a = math.sqrt(length_a)

    length_b = 0
    for y in b:
        length_b = length_b + y * y
    length_b = math.sqrt(length_b)

    return dot / (length_a * length_b)


dog = [0.9, 0.1, 0.3]
puppy = [0.88, 0.12, 0.31]
car = [0.1, 0.8, 0.5]

print("dog and puppy:", round(cosine(dog, puppy), 2))
print("dog and car  :", round(cosine(dog, car), 2))