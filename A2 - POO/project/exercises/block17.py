# =========================================================
# BLOCK 17: MIXINS
# =========================================================

import json


# =========================================================
# EJERCICIO 1
# Mixin para calcular promedio
# =========================================================

def exercise1():

    class AverageMixin:

        def calculate_average(self, grades):
            return sum(grades) / len(grades)

    class Student(AverageMixin):

        def __init__(self, name, grades):
            self.name = name
            self.grades = grades

        def show_average(self):

            average = self.calculate_average(self.grades)

            print(f"Student: {self.name}")
            print(f"Average: {average}")

    student = Student("Daniel", [8, 9, 10])

    student.show_average()


# =========================================================
# EJERCICIO 2
# Validación de email y edad
# =========================================================

def exercise2():

    class ValidationMixin:

        def validate_email(self, email):
            return "@" in email and ".com" in email

        def validate_age(self, age):
            return age >= 18

    class User(ValidationMixin):

        def __init__(self, name, email, age):
            self.name = name
            self.email = email
            self.age = age

        def register(self):

            if not self.validate_email(self.email):
                print("Invalid email")
                return

            if not self.validate_age(self.age):
                print("Invalid age")
                return

            print("User registered successfully")

    user = User("Ana", "ana@gmail.com", 20)

    user.register()


# =========================================================
# EJERCICIO 3
# Exportar datos JSON y CSV
# =========================================================

def exercise3():

    class ExportMixin:

        def export_json(self, data):
            return json.dumps(data, indent=2)

        def export_csv(self, data):

            csv_result = ""

            for row in data:
                csv_result += ",".join(map(str, row.values())) + "\n"

            return csv_result

    class Report(ExportMixin):

        def __init__(self, data):
            self.data = data

        def show_exports(self):

            print("JSON FORMAT:")
            print(self.export_json(self.data))

            print("CSV FORMAT:")
            print(self.export_csv(self.data))

    sales = [
        {"product": "Laptop", "price": 1200},
        {"product": "Mouse", "price": 25}
    ]

    report = Report(sales)

    report.show_exports()