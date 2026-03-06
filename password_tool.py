import re
import random
import string
import math
from colorama import Fore, Style, init

init(autoreset=True)

common_passwords = ["123456", "password", "123456789", "qwerty", "abc123", "password123"]

def calculate_entropy(password):

    charset = 0

    if re.search("[a-z]", password):
        charset += 26
    if re.search("[A-Z]", password):
        charset += 26
    if re.search("[0-9]", password):
        charset += 10
    if re.search("[@#$%&!]", password):
        charset += 6

    if charset == 0:
        return 0

    entropy = len(password) * math.log2(charset)

    return round(entropy, 2)


def check_strength(password):

    if password in common_passwords:
        print(Fore.RED + "This is a very common password!")
        return

    score = 0

    if len(password) >= 8:
        score += 2
    else:
        print(Fore.YELLOW + "Tip: Use at least 8 characters")

    if re.search("[A-Z]", password):
        score += 2
    else:
        print(Fore.YELLOW + "Tip: Add uppercase letters")

    if re.search("[a-z]", password):
        score += 2
    else:
        print(Fore.YELLOW + "Tip: Add lowercase letters")

    if re.search("[0-9]", password):
        score += 2
    else:
        print(Fore.YELLOW + "Tip: Add numbers")

    if re.search("[@#$%&!]", password):
        score += 2
    else:
        print(Fore.YELLOW + "Tip: Add special characters")

    print("\nPassword Score:", score, "/10")

    entropy = calculate_entropy(password)
    print("Password Entropy:", entropy, "bits")

    if score >= 8:
        print(Fore.GREEN + "Strength: Strong Password")
    elif score >= 5:
        print(Fore.BLUE + "Strength: Medium Password")
    else:
        print(Fore.RED + "Strength: Weak Password")


def generate_password():

    length = int(input("Enter password length: "))

    characters = string.ascii_letters + string.digits + "@#$%&!"

    password = ''.join(random.choice(characters) for i in range(length))

    print(Fore.GREEN + "\nGenerated Password:", password)


while True:

    print(Style.BRIGHT + "\nPassword Security Tool")
    print("1. Check Password Strength")
    print("2. Generate Strong Password")
    print("3. Exit")

    choice = input("Enter choice: ")

    if choice == "1":

        pwd = input("Enter password: ")
        check_strength(pwd)

    elif choice == "2":

        generate_password()

    elif choice == "3":

        print(Fore.CYAN + "Exiting...")
        break

    else:

        print(Fore.RED + "Invalid choice")