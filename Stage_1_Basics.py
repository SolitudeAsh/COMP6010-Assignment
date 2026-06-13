# Do not include any extra variables here.
# You must not add any imports.

def GETTING_STARTED():
    pass


def analysis(mystery):
    # IMPORTANT: bool must be checked first
    # because bool is a subclass of int in Python
    if isinstance(mystery, bool):
        return not mystery  # simply flip True ↔ False

    # If value is exactly 0 (int or float), return a smiley
    if mystery == 0 or mystery == 0.0:
        return ":)"

    # If it is a number (int or float), return its reciprocal
    if isinstance(mystery, (int, float)):
        return 1 / mystery

    # If it is a string of length >= 5,
    # return first and fifth character combined
    if isinstance(mystery, str) and len(mystery) >= 5:
        return mystery[0] + mystery[4]

    # Default case if none of the above apply
    return 42


def number_time(a, b):
    # Treat ONLY real integers as integers (exclude bools)
    a_is_int = isinstance(a, int) and not isinstance(a, bool)
    b_is_int = isinstance(b, int) and not isinstance(b, bool)

    # If neither input is an integer
    if not a_is_int and not b_is_int:
        return "No numbers"

    # If exactly one is an integer
    if a_is_int ^ b_is_int:
        return "One number"

    # At this point BOTH are integers

    # If both are even → return None
    if a % 2 == 0 and b % 2 == 0:
        return None

    # If both are odd → return difference
    if a % 2 != 0 and b % 2 != 0:
        return a - b

    # Otherwise (one even, one odd) → return sum
    return a + b


def is_more_than_double(a, b):
    # Check both are valid numbers (excluding bools)
    if (
        isinstance(a, (int, float)) and not isinstance(a, bool)
        and isinstance(b, (int, float)) and not isinstance(b, bool)
    ):
        # Check if a is more than double b
        return a > 2 * b

    # If invalid input → return error message
    return "Oh no"


def redact(plaintext):
    # Only strings are valid input
    if not isinstance(plaintext, str):
        return None

    result = ""

    # Loop through each character and replace based on type
    for ch in plaintext:
        if 'A' <= ch <= 'Z':
            result += 'x'   # uppercase → x
        elif 'a' <= ch <= 'z':
            result += '0'   # lowercase → 0
        elif '0' <= ch <= '9':
            result += 'X'   # digit → X
        else:
            result += ch    # everything else unchanged

    return result


def is_better_wine_than(this_wine, that_wine):
    # Extract values from dictionaries
    v1, c1, p1 = this_wine["vintage"], this_wine["country"], this_wine["price"]
    v2, c2, p2 = that_wine["vintage"], that_wine["country"], that_wine["price"]

    # Calculate age of wines
    age1 = 2026 - v1
    age2 = 2026 - v2

    # Check if wines are French
    french1 = c1[:4].lower() == "fran"
    french2 = c2[:4].lower() == "fran"

    # Check if wines are expensive (>= 500)
    expensive1 = p1 >= 500
    expensive2 = p2 >= 500

    # Rule 1: French wines are better
    if french1 != french2:
        return french1

    # Rule 2: Expensive wines are better
    if expensive1 != expensive2:
        return expensive1

    # Rule 3: Older wines are better
    if age1 != age2:
        return age1 > age2

    # Rule 4: Tie → return False
    return False


def best_wine(wines):
    # If list is empty → no best wine
    if len(wines) == 0:
        return None

    best_index = 0

    # Compare each wine with current best
    for i in range(1, len(wines)):
        if is_better_wine_than(wines[i], wines[best_index]):
            best_index = i

    return best_index


def country_game(countries):
    count = 0

    # Loop through adjacent pairs
    for i in range(len(countries) - 1):
        a = countries[i]
        b = countries[i + 1]

        # Skip empty strings
        if len(a) == 0 or len(b) == 0:
            continue

        # Check last letter of current == first letter of next
        if a[-1] == b[0]:
            count += 1

    return count


def board_plane(first_class, economy_class):
    # Only valid for strings
    if not isinstance(first_class, str) or not isinstance(economy_class, str):
        return None

    result = ""
    i = j = 0  # pointers for both strings

    # Continue until both queues are empty
    while i < len(first_class) or j < len(economy_class):

        # Take up to 3 passengers from first class
        for _ in range(3):
            if i < len(first_class):
                result += first_class[i]
                i += 1

        # Then take 1 from economy
        if j < len(economy_class):
            result += economy_class[j]
            j += 1

    return result