# =========================================================
# BLOCK 14: UNPACKING
# =========================================================


# =========================================================
# EJERCICIO 1
# Desempaquetar valores
# =========================================================

def exercise1():

    values = (10, 20, 30, 40)

    first, *middle, last = values

    print("First:", first)
    print("Middle:", middle)
    print("Last:", last)


# =========================================================
# EJERCICIO 2
# Usar * para enviar argumentos
# =========================================================

def exercise2():

    def multiply(a, b, c):
        return a * b * c

    numbers = [2, 3, 4]

    result = multiply(*numbers)

    print("Result:", result)


# =========================================================
# EJERCICIO 3
# Combinar diccionarios
# =========================================================

def exercise3():

    dict1 = {"a": 1}
    dict2 = {"b": 2}

    combined = {**dict1, **dict2}

    print(combined)