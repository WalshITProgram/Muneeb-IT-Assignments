"""
Working With Functions Assignment (refactor of the While Loops Assignment)

Gathers information for up to 5 employees (ID, name, email, and an
optional address). If the user enters improper data, the program asks
them to re-enter it before moving on. Each employee is stored as a
dictionary, and all of the dictionaries are kept in one list that is
printed at the end.

What changed from the While Loops version:
  - Each piece of data is now gathered by its own function.
  - The repeated checks (forbidden characters, "primarily letters/
    alphanumeric", Y/N prompts) live in small helper functions that
    every field re-uses, instead of being copied and pasted.
  - The main program logic is in main() and reads like an outline.
"""

# ---------------------------------------------------------
# Constants: characters that are NOT allowed in each field
# (from the rules), and the maximum number of employees
# ---------------------------------------------------------
NAME_BAD_CHARS = '!"@#$%^&*()_=+,<>/?;:[]{}\\'
EMAIL_BAD_CHARS = '!"\'#$%^&*()=+,<>/?;:[]{}\\'
ADDRESS_BAD_CHARS = '!"\'@$%^&*_=+<>?;:[]{}'
MAX_EMPLOYEES = 5


# =========================================================
# HELPER FUNCTIONS (re-used by every field below)
# =========================================================

def has_bad_characters(text, bad_chars):
    """Return True if the text contains any character from bad_chars."""
    for character in text:
        if character in bad_chars:
            return True
    return False


def is_primarily(text, character_test):
    """Return True if MORE than half of the non-space characters pass
    character_test (for example str.isalpha or str.isalnum)."""
    non_space_count = 0
    passing_count = 0
    for character in text:
        if character != " ":
            non_space_count += 1
            if character_test(character):
                passing_count += 1
    return non_space_count > 0 and passing_count > non_space_count / 2


def ask_until_valid(prompt, validator):
    """Keep asking the user for input until validator accepts it.

    validator(value) must return an error message (a string) when the
    value is invalid, or None when the value is valid. This one loop
    replaces the separate while loop that used to be copied for every field.
    """
    while True:
        value = input(prompt).strip()
        error_message = validator(value)
        if error_message is None:
            return value            # valid, so hand the value back
        print(error_message + " Please try again.")


def ask_yes_no(prompt):
    """Ask a Y/N question until the user answers Y or N. Returns 'Y' or 'N'."""
    while True:
        answer = input(prompt).strip().upper()
        if answer == "Y" or answer == "N":
            return answer
        print("Please enter Y or N.")


# =========================================================
# VALIDATOR FUNCTIONS (one per field). Each returns an error
# message if the value is bad, or None if the value is good.
# =========================================================

def check_employee_id(value):
    """Rules: required, must be a number, 7 or fewer digits."""
    # .isdigit() is only True when every character is a digit (and the
    # string is not empty), so this covers "required" and "a number"
    if not value.isdigit():
        return "Invalid Employee ID. It is required and must be a number."
    if len(value) > 7:
        return "Invalid Employee ID. It must be 7 digits or fewer."
    return None


def check_employee_name(value):
    """Rules: required, primarily letters, no forbidden characters."""
    if not value:
        return "Invalid Employee Name. It is required."
    if has_bad_characters(value, NAME_BAD_CHARS):
        return "Invalid Employee Name. It contains a character that is not allowed."
    if not is_primarily(value, str.isalpha):
        return "Invalid Employee Name. It must be primarily letters."
    return None


def check_employee_email(value):
    """Rules: required, has an @ and no spaces, primarily alphanumeric,
    no forbidden characters."""
    if not value:
        return "Invalid Email Address. It is required."
    if has_bad_characters(value, EMAIL_BAD_CHARS):
        return "Invalid Email Address. It contains a character that is not allowed."
    if " " in value or "@" not in value:
        return "Invalid Email Address. It must contain an @ symbol and no spaces."
    if not is_primarily(value, str.isalnum):
        return "Invalid Email Address. It must be primarily alphanumeric characters."
    return None


def check_employee_address(value):
    """Rules: optional. If provided, primarily alphanumeric and no
    forbidden characters. A blank address is allowed."""
    if not value:
        return None                 # blank is allowed, so nothing to check
    if has_bad_characters(value, ADDRESS_BAD_CHARS):
        return "Invalid Address. It contains a character that is not allowed."
    if not is_primarily(value, str.isalnum):
        return "Invalid Address. It must be primarily alphanumeric characters."
    return None


# =========================================================
# GATHER FUNCTIONS: one function to gather each piece of data
# =========================================================

def get_employee_id():
    """Gather a valid Employee ID (required)."""
    return ask_until_valid("Please enter the Employee ID: ", check_employee_id)


def get_employee_name():
    """Gather a valid Employee Name (required)."""
    return ask_until_valid("Please enter the Employee Name: ", check_employee_name)


def get_employee_email():
    """Gather a valid Employee Email Address (required)."""
    return ask_until_valid("Please enter the Employee Email Address: ", check_employee_email)


def get_employee_address():
    """Gather a valid Employee Address (NOT required; blank is stored as '')."""
    return ask_until_valid(
        "Please enter the Employee Address (optional, press Enter to skip): ",
        check_employee_address)


# =========================================================
# RECORD BUILDING / MAIN PROGRAM
# =========================================================

def get_employee_record():
    """Gather all four values and return them as one dictionary (one "row").
    Every dictionary uses the exact same keys."""
    return {
        'employee_id': get_employee_id(),
        'employee_name': get_employee_name(),
        'employee_email': get_employee_email(),
        'employee_address': get_employee_address(),
    }


def print_employees(employees):
    """Print the final list, then each record on its own line."""
    print("\nFinal employee list:")
    print(employees)

    print("\nFinal employee list (one record per line):")
    for employee_record in employees:
        print(employee_record)


def main():
    """Run the program: collect up to 5 employees, then print them."""
    # The list acts like our database table; each employee is added to it
    employees = []

    # MAIN LOOP: runs once per employee, up to a maximum of 5.
    # The user can also stop early by answering "N" at the end of a pass.
    while len(employees) < MAX_EMPLOYEES:
        print("\n--- Employee " + str(len(employees) + 1) + " of " + str(MAX_EMPLOYEES) + " ---")

        # Gather every field (each with its own function) and store the record
        employees.append(get_employee_record())

        # Ask whether to add another employee (only if we haven't hit 5 yet)
        if len(employees) < MAX_EMPLOYEES:
            if ask_yes_no("Do you wish to add another employee (Y or N)? ") == "N":
                break               # the user is done, so exit the main loop
        else:
            print("\nThe maximum of " + str(MAX_EMPLOYEES) + " employees has been reached.")

    print_employees(employees)


# Run the program only when this file is executed directly
if __name__ == "__main__":
    main()
