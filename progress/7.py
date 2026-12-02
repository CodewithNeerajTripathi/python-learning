import json

student = {"name": "Asha", "score": 75, "passed": False}

text = json.dumps(student)
print(text)
print(type(text))


back = json.loads(text)
print(back["name"])
print(type(back))

with open("student.json", "w") as f:
    json.dump(student, f, indent=4)

with open("student.json", "r") as f:
    data = json.load(f)

print(data["score"])

book = {
    "title": "Science",
    "price": 250,
    "in_stock": True,
    "tags": ["science", "class 5"]
}

print(json.dumps(book))
   