class Student:
    def __init__(self, name, score):
        self.name = name
        self.score = score

    def result(self):
        if self.score >= 40:
            return f"{self.name} passed"
        else:
            return f"{self.name} failed"
    def add_marks(self, extra):
                self.score = self.score + extra


ravi = Student("Ravi", 80)
asha = Student("Asha", 60)

print(ravi.name)
print(asha.score)
print(ravi.result())
print(asha.result())
ravi = Student("Ravi", 35)
ravi.add_marks(10)
print(ravi.result())


# class Book:
#     def __init__(self , title , price):
#         self.title = title
#         self.price = price

#     def show(self):
#             return f"{self.title} costs {self.price} rupees"

#     def apply_discount(self, percent):
#         self.price = self.price - self.price * percent / 100

# science = Book("Science", 250)
# maths = Book("Maths", 300)

# print(science.show())
# print(maths.show())
# science.apply_discount(50)


# print(science.show())
# print(maths.show())
# maths.apply_discount(50)
# print(maths.show())