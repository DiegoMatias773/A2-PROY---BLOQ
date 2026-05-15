# =========================================================
# BLOCK 3: INPUT AND OUTPUT
# =========================================================


# =========================================================
# EXERCISE 1
# Nombre y edad
# =========================================================

def exercise1():

    name = input("Enter your name: ").strip()

    if name == "":
        raise ValueError("Name cannot be empty")

    age = int(input("Enter your age: "))

    if age < 0:
        raise ValueError("Age cannot be negative")

    print(f"Hello {name}, you are {age} years old")


# =========================================================
# EXERCISE 2
# Suma y promedio
# =========================================================

def exercise2():

    num1 = int(input("Enter first number: "))
    num2 = int(input("Enter second number: "))

    sum_result = num1 + num2
    average = sum_result / 2

    print("Sum:", sum_result)
    print("Average:", average)


# =========================================================
# EXERCISE 3
# Concatenación
# =========================================================

def exercise3():

    number = input("Enter a number: ")

    print(number + "5")