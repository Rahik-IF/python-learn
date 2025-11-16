
# create a class with a method
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    def __str__(self): # for string representation
        return f"{self.name} is {self.age} years old."
    def __repr__(self): # for representation
        return f"Person('{self.name}', {self.age})"

person = Person("Rahik", 21)
print(person) 


#inheritance
class Student(Person):
    def __init__(self, name, age, grade):
        super().__init__(name, age)
        self.grade = grade
    def __str__(self):
        return f"{self.name} is {self.age} years old and is in grade {self.grade}."
    def __repr__(self):
        return f"Student('{self.name}', {self.age}, {self.grade})"

student = Student("Rahik", 21, 12)
print(student) 
 
