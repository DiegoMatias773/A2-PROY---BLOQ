# =========================================================
# BLOCK 10: DICTIONARIES
# =========================================================


# =========================================================
# EXERCISE 1
# Crear diccionario
# =========================================================

def exercise1():

    person = {

        "name": "Andres",
        "age": 20,
        "city": "Guayaquil"
    }

    print(person["name"])
    print(person.get("phone", "Not found"))


# =========================================================
# EXERCISE 2
# Iterar items
# =========================================================

def exercise2():

    data = {

        "name": "Maria",
        "age": 25
    }

    for key, value in data.items():

        print(key, value)


# =========================================================
# EXERCISE 3
# referencia en diccionarios
# =========================================================

def exercise3():

    data = {"a": 1}

    copy_data = data

    copy_data["b"] = 2

    print(data)