# =========================================================
# BLOCK 16: FILES AND JSON
# =========================================================

import json


# =========================================================
# EJERCICIO 1
# Escribir y leer archivos
# =========================================================

def exercise1():

    # Escribir archivo
    with open("data/text_file.txt", "w") as file:
        file.write("Python\n")

    # Leer archivo
    with open("data/text_file.txt", "r") as file:
        content = file.read()

    print(content)


# =========================================================
# EJERCICIO 2
# Guardar y cargar JSON
# =========================================================

def exercise2():

    coordinates = {"x": 10, "y": 20}

    # Guardar JSON
    with open("data/coordinates.json", "w") as file:
        json.dump(coordinates, file, indent=2)

    # Leer JSON
    with open("data/coordinates.json", "r") as file:
        loaded = json.load(file)

    print(loaded)


# =========================================================
# EJERCICIO 3
# Guardar lista de usuarios
# =========================================================

def exercise3():

    users = [
        {"name": "Ana", "age": 20},
        {"name": "Luis", "age": 30}
    ]

    # Guardar usuarios
    with open("data/users.json", "w") as file:
        json.dump(users, file, indent=2)

    # Leer usuarios
    with open("data/users.json", "r") as file:
        loaded_users = json.load(file)

    # Recorrer usuarios
    for user in loaded_users:
        print(user["name"])