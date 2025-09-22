import string

# Texts for analysis
TEXTS = [
    '''Situated about 10 miles west of Kemmerer,
    Fossil Butte is a ruggedly impressive
    topographic feature that rises sharply
    some 1000 feet above Twin Creek Valley
    to an elevation of more than 7500 feet
    above sea level. The butte is located just
    north of US 30 and the Union Pacific Railroad,
    which traverse the valley.''',
    '''At the base of Fossil Butte are the bright
    red, purple, yellow and gray beds of the Wasatch
    Formation. Eroded portions of these horizontal
    beds slope gradually upward from the valley floor
    and steepen abruptly. Overlying them and extending
    to the top of the butte are the much steeper
    buff-to-white beds of the Green River Formation,
    which are about 300 feet thick.''',
    '''The monument contains 8198 acres and protects
    a portion of the largest deposit of freshwater fish
    fossils in the world. The richest fossil fish deposits
    are found in multiple limestone layers, which lie some
    100 feet below the top of the butte. The fossils
    represent several varieties of perch, as well as
    other freshwater genera and herring similar to those
    in modern oceans. Other fish such as paddlefish,
    garpike and stingray are also present.'''
]
# Registered users
USERS = {
    "bob": "123",
    "ann": "pass123",
    "mike": "password123",
    "liz": "pass123"
}
SEPARATOR = "-" * 40  # Output section separator


def login() -> bool:
    """Prompt the user for credentials and verify login.

    Asks for username and password, checks them against the USERS dictionary,
    and prints a welcome message on success.

    Returns:
        True if the login is successful, False otherwise.
    """
    username = input("Username: ")
    password = input("Password: ")
    print(SEPARATOR)

    if username in USERS and USERS[username] == password:
        print(f"Welcome to the app, {username}.")
        return True

    return False


def input_validation(value: str) -> bool:
    """Validate user input for selecting a text.

    Converts the input string to an integer index and checks that it is within
    the valid range of available texts. Prints an error message if the input is
    not a number or is out of range.

    Returns:
        True if the input is a valid index, False otherwise.
    """
    try:
        if 0 <= int(value) - 1 < len(TEXTS):
            return True
        else:
            print("Number out of range.")
            return False
    except ValueError:
        print("No number entered.")
        return False


def analyze_text(text_number: int) -> None:
    """Analyze and display statistics for a selected text.

    Splits the chosen text into words and prints:
    - total number of words,
    - counts of titlecase, uppercase, and lowercase words,
    - count of numeric strings and their sum,
    - a bar chart of word lengths.
    """
    words = TEXTS[text_number - 1].split()
    print(f"There are {len(words)} words in the selected text.")
    print(f"There are", sum(1 for word in words if word.istitle()),
          "titlecase words.")
    print(f"There are", sum(1 for word in words if word.isupper()),
          "uppercase words.")
    print(f"There are", sum(1 for word in words if word.islower()),
          "lowercase words.")

    numbers = [int(word) for word in words if word.isdigit()]
    print(f"There are {len(numbers)} numeric strings.")
    print(f"The sum of all numbers is {sum(numbers)}.")
    print(SEPARATOR)

    word_lengths = {}
    for word in words:
        clean = word.strip(string.punctuation)
        length = len(clean)
        word_lengths[length] = word_lengths.get(length, 0) + 1

    # Bar chart
    print("LEN|  OCCURRENCES  |NR.")
    print(SEPARATOR)
    for length in sorted(word_lengths):
        count = word_lengths[length]
        print(f"{length:>3}|{'*' * count:<20}|{count}")


def main():
    """Run the entry point for the text analysis program.

    Handles user login, checks the availability of texts, and allows the user
    to select a text for analysis. If the login fails or no texts are
    available, the program terminates.
    """
    # Login
    if not login():
        print("Unregistered user, terminating the program.")
        return

    if not len(TEXTS):
        print("No texts to analyze.")
        return

    print(f"We have {len(TEXTS)} texts to be analyzed.")
    print(SEPARATOR)

    # Text analysis
    text_number = input(f"Enter a number btw. 1 and {len(TEXTS)} to select: ")
    print(SEPARATOR)
    if input_validation(text_number):
        analyze_text(int(text_number))


if __name__ == "__main__":
    main()
