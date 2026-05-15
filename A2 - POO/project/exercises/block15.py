# =========================================================
# BLOCK 15: HIGHER-ORDER FUNCTIONS
# =========================================================

from functools import reduce


# =========================================================
# EJERCICIO 1
# Incrementar elementos con map()
# =========================================================

def exercise1():

    numbers = [2, 4, 6]

    incremented = list(map(lambda x: x + 1, numbers))

    print(incremented)


# =========================================================
# EJERCICIO 2
# Filtrar números mayores a 3
# =========================================================

def exercise2():

    numbers = [1, 2, 3, 4, 5]

    filtered = list(filter(lambda x: x > 3, numbers))

    print(filtered)


# =========================================================
# EJERCICIO 3
# Multiplicar usando reduce()
# =========================================================

def exercise3():

    numbers = [1, 2, 3, 4]

    multiplication = reduce(lambda x, y: x * y, numbers)

    print(multiplication)