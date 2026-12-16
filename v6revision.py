
# ==========================================
# PYTHON REVISION MASTER FILE
# V6 - OOP AND MODULES
# ==========================================

# 1. CLASS AND OBJECT

class Student:
    def display(self):
        print("Hello, I am a student")


s1 = Student()
s1.display()


# 2. CONSTRUCTOR (__init__)

class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def display(self):
        print(self.name, self.marks)


s1 = Student("Hari", 90)
s2 = Student("Ram", 85)

s1.display()
s2.display()


# 3. INSTANCE AND CLASS VARIABLES

class College:
    college_name = "IARE"  # Class variable

    def __init__(self, student):
        self.student = student  # Instance variable


s1 = College("Hari")
s2 = College("Ram")

print(s1.student)
print(s2.student)
print(s1.college_name)


# 4. INSTANCE, CLASS AND STATIC METHODS

class Calculator:

    def add(self, a, b):
        return a + b

    @classmethod
    def info(cls):
        print("Calculator class")

    @staticmethod
    def multiply(a, b):
        return a * b


c = Calculator()

print(c.add(10, 20))
Calculator.info()
print(Calculator.multiply(5, 4))


# 5. ENCAPSULATION

class Bank:
    def __init__(self, balance):
        self.__balance = balance

    def show_balance(self):
        print(self.__balance)


b = Bank(5000)
b.show_balance()


# 6. INHERITANCE

class Animal:
    def eat(self):
        print("Eating")


class Dog(Animal):
    def bark(self):
        print("Barking")


d = Dog()
d.eat()
d.bark()


# 7. METHOD OVERRIDING

class Parent:
    def show(self):
        print("Parent class")


class Child(Parent):
    def show(self):
        print("Child class")


obj = Child()
obj.show()


# 8. SUPER()

class Parent:
    def __init__(self):
        print("Parent constructor")


class Child(Parent):
    def __init__(self):
        super().__init__()
        print("Child constructor")


obj = Child()


# 9. POLYMORPHISM

class Cat:
    def sound(self):
        print("Meow")


class Dog:
    def sound(self):
        print("Bark")


animals = [Cat(), Dog()]

for animal in animals:
    animal.sound()


# 10. MODULES

import math
import random

print(math.sqrt(25))
print(random.randint(1, 10))


# 11. CUSTOM MODULE EXAMPLE
# Suppose another file is named mymodule.py
#
# def greet():
#     print("Hello Hari")
#
# In this file:
#
# import mymodule
# mymodule.greet()


# 12. __name__ == "__main__"

def main():
    print("Program started")


if __name__ == "__main__":
    main()


# ==========================================
# END OF V6
# ==========================================
