import sqlite3

from config import DB_PATH


def connect():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init():
    with connect() as conn:
        conn.executescript(
            """
            CREATE TABLE IF NOT EXISTS products (id INTEGER PRIMARY KEY, name TEXT, price REAL);
            CREATE TABLE IF NOT EXISTS users (id INTEGER PRIMARY KEY, email TEXT, password_hash TEXT);
            DELETE FROM products;
            DELETE FROM users;
            INSERT INTO products (name, price) VALUES ('Notebook', 4.5), ('Pen', 1.2), ('Backpack', 39.0);
            """
        )


def search_products(term):
    with connect() as conn:
        query = "SELECT id, name, price FROM products WHERE name LIKE '%" + term + "%'"
        return [dict(row) for row in conn.execute(query)]


def get_product(product_id):
    with connect() as conn:
        row = conn.execute(
            "SELECT id, name, price FROM products WHERE id = ?", (product_id,)
        ).fetchone()
        return dict(row) if row else None


def add_user(email, password_hash):
    with connect() as conn:
        conn.execute(
            "INSERT INTO users (email, password_hash) VALUES (?, ?)", (email, password_hash)
        )
