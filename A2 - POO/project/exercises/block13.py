# =========================================================
# BLOCK 13: DECORATORS
# =========================================================


# =========================================================
# EJERCICIO 1
# Decorador que imprime "Starting..."
# =========================================================

def exercise1():

    def start(function):

        def wrapper():
            print("Starting...")
            function()

        return wrapper

    @start
    def message():
        print("Program running")

    message()


# =========================================================
# EJERCICIO 2
# Decorador que valida números positivos
# =========================================================

def exercise2():

    def validate_positive(function):

        def wrapper(number):

            if number < 0:
                print("Error: number must be positive")
                return None

            return function(number)

        return wrapper

    @validate_positive
    def square(number):
        return number ** 2

    print(square(5))
    print(square(-3))


# =========================================================
# EJERCICIO 3
# Decorador log
# =========================================================

def exercise3():

    def log(function):

        def wrapper(a, b):
            print("Calling function...")
            return function(a, b)

        return wrapper

    @log
    def add(a, b):
        return a + b

    print(add(2, 3))