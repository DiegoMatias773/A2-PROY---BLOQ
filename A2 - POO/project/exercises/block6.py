# =========================================================
# BLOCK 6: LOOPS
# =========================================================


# =========================================================
# EXERCISE 1
# Imprimir del 1 al 10 con while
# =========================================================

def exercise1():

    counter = 1

    while counter <= 10:

        print(counter)

        counter += 1


# =========================================================
# EXERCISE 2
# enumerate()
# =========================================================

def exercise2():

    fruits = ["apple", "banana", "orange"]

    for index, fruit in enumerate(fruits):

        print(index, fruit)


# =========================================================
# EXERCISE 3
# List comprehension
# =========================================================

def exercise3():

    squares = [x**2 for x in range(1, 11) if x % 2 == 0]

    print(squares)