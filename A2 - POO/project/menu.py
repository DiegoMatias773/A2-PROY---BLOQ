# =========================================================
# REUSABLE MENU CLASS WITH VALIDATION
# =========================================================

class Menu:

    def __init__(self, title, options):

        self.title = title
        self.options = options


    # =========================================================
    # SHOW MENU
    # =========================================================

    def show(self):

        while True:

            print("\n" + "=" * 60)
            print(self.title)
            print("=" * 60)

            # =========================================================
            # SHOW OPTIONS
            # =========================================================

            for key, option in self.options.items():

                print(f"{key}. {option['text']}")


            # =========================================================
            # INPUT VALIDATION
            # =========================================================

            choice = input("\nSelect an option: ").strip()


            # =========================================================
            # VALIDATE EMPTY INPUT
            # =========================================================

            if choice == "":

                print("\n[ERROR] Option cannot be empty")
                continue


            # =========================================================
            # VALIDATE OPTION EXISTS
            # =========================================================

            if choice not in self.options:

                print("\n[ERROR] Invalid option")
                continue


            # =========================================================
            # GET ACTION
            # =========================================================

            action = self.options[choice]["action"]


            # =========================================================
            # BACK OR EXIT
            # =========================================================

            if action is None:

                print("\nReturning...")
                break


            # =========================================================
            # EXECUTE FUNCTION
            # =========================================================

            try:

                print("\n" + "-" * 60)

                action()

                print("-" * 60)

            except ValueError as error:

                print(f"\n[VALUE ERROR] {error}")

            except TypeError as error:

                print(f"\n[TYPE ERROR] {error}")

            except ZeroDivisionError:

                print("\n[ERROR] Cannot divide by zero")

            except FileNotFoundError:

                print("\n[ERROR] File not found")

            except Exception as error:

                print(f"\n[UNEXPECTED ERROR] {error}")


            # =========================================================
            # PAUSE PROGRAM
            # =========================================================

            input("\nPress ENTER to continue...")