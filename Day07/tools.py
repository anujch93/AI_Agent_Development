from datetime import datetime
import random
import secrets
import string

#1 Date time tool
def get_current_time():
    """Return the current date and time."""
    """ %d -> date, %m -> month, %Y -> year, %I -> hour, %M -> minute, %S -> second, %p -> AM/PM """
    return datetime.now().strftime("%d-%m-%Y %I:%M:%S %p")


#2 Random number generator tool
def roll_dice():
    """Return random number b/w 1 to 6."""
    return random.randint(1, 6)

#3 secrets number generator tool
def generate_password(length = 12):
    """Generate a secure random password."""
    characters = (
        string.ascii_letters +
        string.digits +
        string.punctuation
    )

    password = ""
    for _ in range(length):
        password += secrets.choice(characters)

    return password

#4 Text file reader tool
def read_text_file(filename):
    """ with statement ensures file is closed after operation."""
    try:
        with open(filename, 'r') as file:
            return file.read()
    except FileNotFoundError:
        return "Error: File not found."