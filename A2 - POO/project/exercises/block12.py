# =========================================================
# BLOCK 12: EXCEPTIONS
# =========================================================


# =========================================================
# EXERCISE 1
# ValueError
# =========================================================

def exercise1():

    try:

        number = int(input("Enter a number: "))

        print(number)

    except ValueError:

        print("Invalid number")


# =========================================================
# EXERCISE 2
# IndexError
# =========================================================

def exercise2():

    numbers = [1, 2, 3]

    try:

        print(numbers[5])

    except IndexError:

        print("Index out of range")


# =========================================================
# EXERCISE 3
# múltiples excepciones
# =========================================================

def exercise3():

    try:

        number = int(input("Enter number: "))

        print(10 / number)

    except ValueError:

        print("Invalid value")

    except ZeroDivisionError:

        print("Cannot divide by zero")