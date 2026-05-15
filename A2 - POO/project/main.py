# =========================================================
# IMPORT MENU CLASS
# =========================================================

from menu import Menu


# =========================================================
# IMPORT BLOCKS
# =========================================================

import exercises.block0 as block0
import exercises.block1 as block1
import exercises.block2 as block2
import exercises.block3 as block3
import exercises.block4 as block4
import exercises.block5 as block5
import exercises.block6 as block6
import exercises.block7 as block7
import exercises.block8 as block8
import exercises.block9 as block9
import exercises.block10 as block10
import exercises.block11 as block11
import exercises.block12 as block12
import exercises.block13 as block13
import exercises.block14 as block14
import exercises.block15 as block15
import exercises.block16 as block16
import exercises.block17 as block17


# =========================================================
# GENERIC BLOCK MENU
# =========================================================

def create_block_menu(title, module):

    options = {

        # =========================================================
        # EXERCISE 1
        # =========================================================

        "1": {
            "text": "Exercise 1",
            "action": module.exercise1
        },

        # =========================================================
        # EXERCISE 2
        # =========================================================

        "2": {
            "text": "Exercise 2",
            "action": module.exercise2
        },

        # =========================================================
        # EXERCISE 3
        # =========================================================

        "3": {
            "text": "Exercise 3",
            "action": module.exercise3
        },

        # =========================================================
        # BACK
        # =========================================================

        "0": {
            "text": "Back",
            "action": None
        }
    }

    menu = Menu(title, options)

    menu.show()


# =========================================================
# MAIN MENU
# =========================================================

main_options = {

    "0": {
        "text": "Block 0",
        "action": lambda: create_block_menu(
            "BLOCK 0",
            block0
        )
    },

    "1": {
        "text": "Block 1 - Data Types",
        "action": lambda: create_block_menu(
            "BLOCK 1 - DATA TYPES",
            block1
        )
    },

    "2": {
        "text": "Block 2 - Operators",
        "action": lambda: create_block_menu(
            "BLOCK 2 - OPERATORS",
            block2
        )
    },

    "3": {
        "text": "Block 3 - Input and Output",
        "action": lambda: create_block_menu(
            "BLOCK 3 - INPUT AND OUTPUT",
            block3
        )
    },

    "4": {
        "text": "Block 4 - Conditionals",
        "action": lambda: create_block_menu(
            "BLOCK 4 - CONDITIONALS",
            block4
        )
    },

    "5": {
        "text": "Block 5 - OOP",
        "action": lambda: create_block_menu(
            "BLOCK 5 - OOP",
            block5
        )
    },

    "6": {
        "text": "Block 6 - Loops",
        "action": lambda: create_block_menu(
            "BLOCK 6 - LOOPS",
            block6
        )
    },

    "7": {
        "text": "Block 7 - Functions",
        "action": lambda: create_block_menu(
            "BLOCK 7 - FUNCTIONS",
            block7
        )
    },

    "8": {
        "text": "Block 8 - Lists",
        "action": lambda: create_block_menu(
            "BLOCK 8 - LISTS",
            block8
        )
    },

    "9": {
        "text": "Block 9 - Tuples",
        "action": lambda: create_block_menu(
            "BLOCK 9 - TUPLES",
            block9
        )
    },

    "10": {
        "text": "Block 10 - Dictionaries",
        "action": lambda: create_block_menu(
            "BLOCK 10 - DICTIONARIES",
            block10
        )
    },

    "11": {
        "text": "Block 11 - Sets",
        "action": lambda: create_block_menu(
            "BLOCK 11 - SETS",
            block11
        )
    },

    "12": {
        "text": "Block 12 - Exceptions",
        "action": lambda: create_block_menu(
            "BLOCK 12 - EXCEPTIONS",
            block12
        )
    },

    "13": {
        "text": "Block 13 - Decorators",
        "action": lambda: create_block_menu(
            "BLOCK 13 - DECORATORS",
            block13
        )
    },

    "14": {
        "text": "Block 14 - Unpacking",
        "action": lambda: create_block_menu(
            "BLOCK 14 - UNPACKING",
            block14
        )
    },

    "15": {
        "text": "Block 15 - Higher-Order Functions",
        "action": lambda: create_block_menu(
            "BLOCK 15 - HIGHER-ORDER FUNCTIONS",
            block15
        )
    },

    "16": {
        "text": "Block 16 - Files and JSON",
        "action": lambda: create_block_menu(
            "BLOCK 16 - FILES AND JSON",
            block16
        )
    },

    "17": {
        "text": "Block 17 - Mixins",
        "action": lambda: create_block_menu(
            "BLOCK 17 - MIXINS",
            block17
        )
    },

    "99": {
        "text": "Exit",
        "action": None
    }
}


# =========================================================
# START PROGRAM
# =========================================================

main_menu = Menu(
    "PYTHON EXERCISES SYSTEM",
    main_options
)

main_menu.show()