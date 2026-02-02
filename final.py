import random
import datetime

class PasswordTool:

    def __init__(self):
        self.uppercase = (
            'A','B','C','D','E','F','G','H','I','J',
            'K','L','M','N','O','P','Q','R','S','T',
            'U','V','W','X','Y','Z'
        )

        self.lowercase = (
            'a','b','c','d','e','f','g','h','i','j',
            'k','l','m','n','o','p','q','r','s','t',
            'u','v','w','x','y','z'
        )

        self.numbers = (
            '0','1','2','3','4','5','6','7','8','9'
        )

        self.symbols = (
            '!','@','#','$','%','&','*'
        )

        self.all_characters = (
            self.uppercase +
            self.lowercase +
            self.numbers +
            self.symbols
        )

    def generate_password(self, current_user):

        length = int(input("Enter password length: "))

        password = ""

        for i in range(length):
            password = password + random.choice(self.all_characters)

        print("Generated Password:", password)

        save = input("Do you want to save this password? (yes/no): ")

        if save.lower() == "yes":
            account = input("Enter account name (e.g., Instagram): ")
            self.save_password(current_user, account, password)

    def check_password(self):

        password = input("Enter password to check: ")

        has_upper = False
        has_lower = False
        has_digit = False
        has_symbol = False

        for ch in password:
            if ch.isupper():
                has_upper = True
            elif ch.islower():
                has_lower = True
            elif ch.isdigit():
                has_digit = True
            else:
                has_symbol = True

        if len(password) >= 8 and has_upper and has_lower and has_digit and has_symbol:
            print("Password Strength: STRONG")
        else:
            print("Password Strength: WEAK")

    def save_password(self, username, account, password):

        file = open("saved_passwords.txt", "a")

        current_time = datetime.datetime.now()

        file.write("User: " + username + "\n")
        file.write("Account: " + account + "\n")
        file.write("Password: " + password + "\n")
        file.write("Saved on: " + str(current_time) + "\n")
        file.write("-----------------------------\n")

        file.close()

        print("Password saved successfully.")

    def view_passwords(self, current_user):

        try:
            file = open("saved_passwords.txt", "r")
            data = file.readlines()
            file.close()

            print("\nSaved Passwords for user:", current_user)
            print("------------------------------------")

            found = False

            for line in data:
                if "User: " + current_user in line:
                    found = True
                if found:
                    print(line.strip())
                if "-----------------------------" in line:
                    found = False

        except FileNotFoundError:
            print("No saved passwords file found.")


# MAIN PROGRAM

tool = PasswordTool()

print("WELCOME TO PASSWORD APPLICATION")

current_user = input("Enter your username: ")

while True:

    print("\nLogged in as:", current_user)

    print("1. Generate Password")
    print("2. Check Password Strength")
    print("3. View My Saved Passwords")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == '1':
        tool.generate_password(current_user)

    elif choice == '2':
        tool.check_password()

    elif choice == '3':
        tool.view_passwords(current_user)

    elif choice == '4':
        print("Exiting program. Thank you!")
        break

    else:
        print("Invalid choice. Try again.")
