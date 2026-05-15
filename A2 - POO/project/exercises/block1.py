# =========================================================
# BLOCK 1: DATA TYPES
# =========================================================


# =========================================================
# EXERCISE 1
# Declarar variables de tipos simples y complejos
# =========================================================

def exercise1():

    # Simple types
    number = 10
    decimal = 5.5
    text = "Hello"
    status = True

    # Complex types
    my_list = [1, 2, 3]
    my_tuple = (4, 5, 6)
    my_dict = {"name": "Andres"}
    my_set = {"red", "blue"}

    print(number)
    print(decimal)
    print(text)
    print(status)

    print(my_list)
    print(my_tuple)
    print(my_dict)
    print(my_set)


# =========================================================
# EXERCISE 2
# Lista con 5 elementos
# =========================================================

def exercise2():

    fruits = ["apple", "banana", "orange", "grape", "mango"]

    print(fruits[0])
    print(fruits[-1])
    print(fruits[1:4])


# =========================================================
# EXERCISE 3
# Clase con str, list y dict
# =========================================================

def exercise3():

    class DataExample:

        def show_data(self):

            text = "Python"

            fruits = ["apple", "banana", "orange"]

            person = {
                "name": "Andres",
                "age": 20
            }

            print(text[0])
            print(fruits[-1])
            print(person["name"])

    example = DataExample()

    example.show_data()