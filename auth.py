
import json
import hashlib
import secrets
from pathlib import Path


USER_FILE = Path(__file__).with_name("users.json")


def load_users():

    if USER_FILE.exists():
        with open(USER_FILE, "r") as file:
            return json.load(file)

    return {}


def save_users(users):

    with open(USER_FILE, "w") as file:
        json.dump(users, file, indent=4)

    print("SAVED FILE LOCATION:", USER_FILE.resolve())
    print("File exists:", USER_FILE.exists())



def hash_password(password, salt):

    password_hash = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode(),
        salt.encode(),
        200000
    )

    return password_hash.hex()


def register_user():

    users = load_users()

    print("\n===== USER REGISTRATION =====")

    username = input("Create username: ").strip().lower()

    if not username:
        print("Username cannot be empty!")
        return

    if username in users:
        print("Username already exists!")
        return

    password = input("Create password: ")

    if len(password) < 8:
        print("Password must contain at least 8 characters!")
        return

    salt = secrets.token_hex(16)

    password_hash = hash_password(password, salt)

    users[username] = {
        "salt": salt,
        "password_hash": password_hash
    }

    save_users(users)

    print("\nAccount created successfully!")



def login_user():
    users = load_users()

    print("\n===== USER LOGIN =====")

    username = input("Enter username: ").strip().lower()

    if username not in users:
        print("Username not found!")
        return None

    password = input("Enter password: ")

    salt = users[username]["salt"]

    entered_hash = hash_password(password, salt)

    saved_hash = users[username]["password_hash"]

    if secrets.compare_digest(entered_hash, saved_hash):
        print("\nLogin successful!")
        print("Welcome,", username)
        return username
    else:
        print("\nIncorrect password!")
        return None
