# =========================================================
# BLOCK 8: LISTS
# =========================================================


# =========================================================
# EXERCISE 1
# append() y sort()
# =========================================================

def exercise1():

    numbers = []

    numbers.append(5)
    numbers.append(1)
    numbers.append(9)

    numbers.sort()

    print(numbers)


# =========================================================
# EXERCISE 2
# suma, máximo y mínimo
# =========================================================

def exercise2():

    numbers = [5, 3, 8, 1, 9, 3]

    print("Sum:", sum(numbers))
    print("Max:", max(numbers))
    print("Min:", min(numbers))


# =========================================================
# EXERCISE 3
# referencia vs copia
# =========================================================

def exercise3():

    original = [1, 2, 3]

    copy_reference = original

    copy_reference.append(4)

    print(original)
    print(copy_reference)