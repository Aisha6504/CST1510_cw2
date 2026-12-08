from pathlib import Path
import bcrypt
import sqlite3

USERS_FILE = Path(__file__).parent / "DATA" / "users.txt"
DB_PATH =  Path(__file__).parent / "DATA" / "app.db"


def hash_password(password):
    """Hash a password and return it as text."""
    binary_password = password.encode("utf-8")
    salt = bcrypt.gensalt()
    hashed_password = bcrypt.hashpw(binary_password, salt)
    return hashed_password.decode("utf-8")


def is_valid_password(password, hashed_password):
    """Check whether a password matches a stored hash."""
    return bcrypt.checkpw(
        password.encode("utf-8"),
        hashed_password.encode("utf-8")
    )


def password_meets_requirements(password):
    """Password must be more than 8 characters and contain a special character."""
    special_characters = "!@#$%^&*()-_=+[]{}|;:',.<>?/\\"

    if len(password) <= 8:
        return False

    for char in password:
        if char in special_characters:
            return True

    return False


def user_exists(username):
    """Check whether a username already exists."""
    if not USERS_FILE.exists():
        return False

    with open(USERS_FILE, "r") as file:
        for line in file:
            stored_username, _ = line.strip().split(",", 1)

            if stored_username.lower() == username.lower():
                return True

    return False


def register(conn,username, password):
    username = username.strip()

    if username == "" or "," in username:
        print("Username cannot be empty or contain a comma.")
        return

    if user_exists(username):
        print("That username is already taken.")
        return

    if not password_meets_requirements(password):
        print("Password must be longer than 8 characters and contain a special character.")
        return

    USERS_FILE.parent.mkdir(exist_ok=True)

    with open(USERS_FILE, "a") as file:
        hashed_password = hash_password(password)
        file.write(f"{username},{hashed_password}\n")

    print(f"User {username} registered successfully.")


def login(username, password):
    username = username.strip()

    if not USERS_FILE.exists():
        print("No users have been registered yet.")
        return False

    with open(USERS_FILE, "r") as file:
        for line in file:
            stored_username, stored_hashed_password = line.strip().split(",", 1)

            if stored_username.lower() == username.lower():

                if is_valid_password(password, stored_hashed_password):
                    print("Login successful.")
                    print(f"Welcome, {username}!")
                    return True

                print("Wrong username or password.")
                return False

    print("Wrong username or password.")
    return False

def connect_db(db_path=DB_PATH):
    """ Connect to the SQLite database and return the connection."""
    conn = sqlite3.connect(DB_PATH)
    return conn

def create_users_table(conn):
     cursor = conn.cursor()
     cursor.execute("""CREATE TABLE IF NOT EXISTS user(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
         username TEXT UNIQUE NOT NULL,
         password_hash TEXT NOT NULL,
        )  """)
     conn.commit()

def add_user_to_db(conn,username,hash_password):
    cursor =conn.cursor()
    cursor.execute("INSERT INTO users(username,password_hash)VALUES(?,?)",("Anna29",hash))
    conn.commit
    return True,"User added to database."


if __name__ == "__main__":
    conn = connect_db()
    register_user(conn,"Anna","Password123$")