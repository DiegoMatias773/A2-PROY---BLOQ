# =========================================================
# BLOCK 7: FUNCTIONS
# =========================================================


# =========================================================
# EXERCISE 1
# Función doble
# =========================================================

def exercise1():

    def double(x):

        return x * 2

    print(double(5))


# =========================================================
# EXERCISE 2
# *args
# =========================================================

def exercise2():

    def sum_numbers(*numbers):

        return sum(numbers)

    print(sum_numbers(1, 2, 3, 4))


# =========================================================
# EXERCISE 3
# Factorial recursivo
# =========================================================

def exercise3():

    def factorial(n):

        if n == 0:
            return 1

        return n * factorial(n - 1)

    print(factorial(5))