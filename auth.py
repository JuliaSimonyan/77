
import sqlite3
import hashlib
import secrets
import hmac
import re
from pathlib import Path
from contextlib import closing

# Database location: same folder as auth.py
DB_PATH = Path(__file__).resolve().parent / "users.db"

# Password security settings
ITERATIONS = 600_000
SALT_SIZE = 16


def get_connection():
    connection = sqlite3.connect(str(DB_PATH), timeout=15)
    connection.row_factory = sqlite3.Row
    return connection



def initialize_database():
    with closing(get_connection()) as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                surname TEXT NOT NULL,
                age INTEGER,
                email TEXT NOT NULL COLLATE NOCASE UNIQUE,
                password_salt TEXT NOT NULL,
                password_hash TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)

        columns = {
            row["name"]
            for row in conn.execute("PRAGMA table_info(users)").fetchall()
        }

        # Migrate the old database column name
        if "first_name" in columns and "name" not in columns:
            conn.execute("""
                ALTER TABLE users
                RENAME COLUMN first_name TO name
            """)

        conn.commit()


def hash_password(password, salt):
    return hashlib.pbkdf2_hmac(
        "sha256",
        password.encode("utf-8"),
        salt,
        ITERATIONS
    ).hex()


def register_user(name, surname, age, email, password):
    name = (name or "").strip()
    surname = (surname or "").strip()
    email = (email or "").strip().lower()

    if not name or not surname:
        return False, "Լրացրեք անունը և ազգանունը։"

    if not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", email):
        return False, "Մուտքագրեք ճիշտ էլեկտրոնային փոստ։"

    if not isinstance(password, str) or not 8 <= len(password) <= 128:
        return False, "Գաղտնաբառը պետք է լինի 8-128 նիշ։"

    try:
        age = int(age) if age is not None else None
    except (TypeError, ValueError):
        return False, "Տարիքը պետք է լինի թիվ։"

    if age is not None and not 13 <= age <= 120:
        return False, "Տարիքը վավեր չէ։"

    salt = secrets.token_bytes(SALT_SIZE)
    password_hash = hash_password(password, salt)

    try:
        with closing(get_connection()) as conn:
            conn.execute("""
                INSERT INTO users (
                    name,
                    surname,
                    age,
                    email,
                    password_salt,
                    password_hash
                )
                VALUES (?, ?, ?, ?, ?, ?)
            """, (
                name,
                surname,
                age,
                email,
                salt.hex(),
                password_hash
            ))
            conn.commit()

        return True, "Հաշիվը հաջողությամբ ստեղծվել է։"

    except sqlite3.IntegrityError:
        return False, "Այս էլեկտրոնային փոստով հաշիվ արդեն գոյություն ունի։"

    except sqlite3.Error:
        return False, "Գրանցման ժամանակ սխալ առաջացավ։"


def authenticate_user(email, password):
    email = (email or "").strip().lower()

    if not email or not isinstance(password, str) or not password:
        return None

    try:
        with closing(get_connection()) as conn:
            user = conn.execute("""
                SELECT id, name, surname, age, email,
                       password_salt, password_hash
                FROM users
                WHERE email = ? COLLATE NOCASE
            """, (email,)).fetchone()

    except sqlite3.Error:
        return None

    if user is None:
        return None

    try:
        salt = bytes.fromhex(user["password_salt"])
    except (ValueError, TypeError):
        return None

    entered_hash = hash_password(password, salt)

    if not hmac.compare_digest(
        entered_hash,
        user["password_hash"]
    ):
        return None

    return {
        "id": user["id"],
        "name": user["name"],
        "surname": user["surname"],
        "age": user["age"],
        "email": user["email"]
    }


# Initialize database automatically
initialize_database()
