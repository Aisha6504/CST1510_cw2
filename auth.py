from pathlib import Path

import bcrypt

USERS_FILE = Path(__file__).parent / "DATA" / "users.txt"


def generate_hash(password: str)-> str:
    """Generate a hashed password using bcrypt"""
    salt = bcrypt.gensalt()
    binary_password = password.encode("utf-8")
    hashed_password = bcrypt.hashpw(binary_password, salt)
    return hashed_password.decode("utf-8")

def is_valid_hash(password, hashed):
    """Check if the provided password matches the hashed."""
    binary_password = password.encode("utf-8")
    binary_hashed = hashed.encode("utf-8")
    return bcrypt.checkpw(binary_password,binary_hashed)

def user_exists(username, path=USERS_FILE):
    """True if this username is already in the file."""
    if not path.exists():
        return False
    with open(path, "r") as file:
        for line in file:
            stored_name, _ = line.strip().split(",", 1)
            if stored_name.lower() == username.lower():
                return True
    return False

def register_user(username, password, path=USERS_FILE):
    """Add a new user. Returns (True or False, a message)."""
    username = username.strip()
    if username == "" or "," in username:
        return False, "Username cannot be empty or contain a comma."
    if user_exists(username, path):
            return False, "That username is already taken."
    if len(password) < 8:
        return False, "Password must be at least 8 characters."
    path.parent.mkdir(exist_ok=True)
    with open(path, "a") as file:
        file.write(f"{username},{generate_hash(password)}\n")
    return True, "Registered. You can log in now."


def login_user(username, password, path=USERS_FILE):
    """Authenticate a user by checking their username and password."""
    with open(path,'r') as f:
        for line in f:
            stored_username,stored_hashed = line.strip().split(',')
            if stored_username==username:
                if is_valid_hash(password,stored_hashed):
                    return True,"Login successful."
                else:
                    return False, "Incorrect password."
                return False, "Username not found,"

print("Program started")
if __name__ == "__main__":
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
            