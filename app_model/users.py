from pathlib import Path
import bcrypt
import sqlite3

USERS_FILE = Path(__file__).parent / "DATA" / "users.txt"
DB_PATH = Path(__file__).parent / "DATA" / "app.db"


def generate_hash(password):
    """Turn a password into a bcrypt hash."""
    byte_password = password.encode("utf-8")
    salt = bcrypt.gensalt()
    hashed = bcrypt.hashpw(byte_password, salt)
    return hashed.decode("utf-8")


def is_valid_hash(password, hashed):
    """True if password matches the stored hash."""
    return bcrypt.checkpw(
        password.encode("utf-8"),
        hashed.encode("utf-8")
    )


def connect_db():
    conn = sqlite3.connect(DB_PATH)
    return conn


def add_user_to_db(conn, username, password_hash):
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO users(username, password_hash) VALUES(?, ?)",
        (username, password_hash)
    )
    conn.commit()
    return True, "User added to database."


def get_user_by_username(conn, username):
    cursor = conn.cursor()
    cursor.execute(
        "SELECT * FROM users WHERE username = ?",
        (username,)
    )
    return cursor.fetchone()


def user_exists(username, path=USERS_FILE):
    if not path.exists():
        return False

    with open(path, "r") as file:
        for line in file:
            user, _ = line.strip().split(",")
            if user == username:
                return True

    return False


def password_meets_requirements(password):
    """Password must be more than 8 characters and contain a special character."""
    special_characters = "!@#$%^&*()-_=+[]{}|;:',.<>?/\\"

    if len(password) <= 8:
        return False

    for char in password:
        if char in special_characters:
            return True

    return False


def register_user(conn, username, password):
    username = username.strip()

    if user_exists(username):
        return False, "That username is already taken."

    if not password_meets_requirements(password):
        return False, (
            "Password must be longer than 8 characters "
            "and contain a special character."
        )

    password_hash = generate_hash(password)

    add_user_to_db(conn, username, password_hash)

    USERS_FILE.parent.mkdir(exist_ok=True)

    with open(USERS_FILE, "a") as file:
        file.write(f"{username},{password_hash}\n")

    return True, f"User {username} registered successfully."


def login_user(conn, username, password):
    """Check a username and password."""

    user = get_user_by_username(conn, username)

    if user is None:
        return False, "User not found"

    user_id, user_name, hash_password = user

    if is_valid_hash(password, hash_password):
        return True, "Welcome back"

    return False, "Wrong username or password"


if __name__ == "__main__":
    conn = connect_db()

    user = get_user_by_username(conn, "Anna29")

    if user:
        user_id, user_name, password_hash = user
        print(user_id, user_name, password_hash)
    else:
        print("User not found")