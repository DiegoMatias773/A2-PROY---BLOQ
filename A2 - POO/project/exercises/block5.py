# =========================================================
# BLOCK 5: OOP
# =========================================================


# =========================================================
# EXERCISE 1
# Identifica 5 clases para modelar un sistema biblioteca
# =========================================================

def exercise1():

    print("Book")
    print("User")
    print("Loan")
    print("Author")
    print("Category")


# =========================================================
# EXERCISE 2
# Clase Person
# =========================================================

def exercise2():

    class Person:

        def __init__(self, name, age):

            if age < 0:
                raise ValueError("Age cannot be negative")

            self.name = name
            self.age = age


    person1 = Person("Andres", 20)
    person2 = Person("Maria", 22)
    person3 = Person("Carlos", 19)

    print(person1.name, person1.age)
    print(person2.name, person2.age)
    print(person3.name, person3.age)


# =========================================================
# EXERCISE 3
# Diferencia entre clase y objeto
# =========================================================

def exercise3():

    print("A class is a template")
    print("An object is an instance of a class")