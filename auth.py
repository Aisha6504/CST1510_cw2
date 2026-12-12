from pathlib import Path

import bcrypt

USERS_FILE = Path(__file__).parent / "DATA" / "users.txt"


while True:
        choice = input("Choose an option \n1. Register\n2. Login\n3. Exit")
        if choice == "1":
            username = input("Enter username:")
            password = input("Enter password:")
            sucess,message = register_user(username,password)
            print(message)
        elif choice == "2":
            username = input("Enter username:")
            password = input("Enter password:")
            sucess,message = login_user(username,password)
            print(message)
        elif choice == "3":
            print("Exiting....")
        break