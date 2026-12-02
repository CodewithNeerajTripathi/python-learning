from pydantic import BaseModel

class Student(BaseModel):
    name: str
    age: int

s = Student(name="Neeraj", age=25)

print(s.name)
print(s.age)