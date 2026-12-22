"""Assessment 5: constraints, foreign keys, indexes, and views in SQLite."""

from pathlib import Path
import sqlite3


DB_PATH = Path(__file__).with_name("company_db.db")


def setup_database(connection: sqlite3.Connection) -> None:
    connection.execute("PRAGMA foreign_keys = ON")
    connection.executescript(
        """
        CREATE TABLE IF NOT EXISTS users (
            user_id INTEGER PRIMARY KEY,
            user_name VARCHAR(50) NOT NULL,
            email VARCHAR(100) NOT NULL UNIQUE,
            password TEXT NOT NULL
        );

        CREATE TABLE IF NOT EXISTS orders (
            order_id INTEGER PRIMARY KEY,
            user_id INTEGER NOT NULL,
            product_name VARCHAR(100) NOT NULL,
            amount REAL NOT NULL CHECK (amount >= 0),
            order_date TEXT NOT NULL,
            FOREIGN KEY (user_id) REFERENCES users (user_id)
        );

        CREATE INDEX IF NOT EXISTS idx_users_email ON users (email);

        CREATE VIEW IF NOT EXISTS user_order_summary AS
        SELECT
            u.user_id,
            u.user_name,
            u.email,
            COUNT(o.order_id) AS order_count,
            COALESCE(SUM(o.amount), 0) AS total_order_amount
        FROM users AS u
        LEFT JOIN orders AS o ON o.user_id = u.user_id
        GROUP BY u.user_id, u.user_name, u.email;
        """
    )

    if connection.execute("SELECT COUNT(*) FROM users").fetchone()[0] == 0:
        connection.executemany(
            "INSERT INTO users (user_id, user_name, email, password) VALUES (?, ?, ?, ?)",
            [
                (1, "Amit", "amit@example.com", "demo-password-1"),
                (2, "Diya", "diya@example.com", "demo-password-2"),
                (3, "Kabir", "kabir@example.com", "demo-password-3"),
            ],
        )
    if connection.execute("SELECT COUNT(*) FROM orders").fetchone()[0] == 0:
        connection.executemany(
            """INSERT INTO orders (order_id, user_id, product_name, amount, order_date)
               VALUES (?, ?, ?, ?, ?)""",
            [
                (1001, 1, "Keyboard", 2499.00, "2026-12-01"),
                (1002, 1, "Mouse", 999.00, "2026-12-03"),
                (1003, 2, "Notebook", 299.00, "2026-12-05"),
            ],
        )
    connection.commit()


def main() -> None:
    with sqlite3.connect(DB_PATH) as connection:
        setup_database(connection)

        print("===== USERS TABLE =====")
        for row in connection.execute(
            "SELECT user_id, user_name, email FROM users ORDER BY user_id"
        ):
            print(*row, sep=" | ")

        print("\n===== ORDERS TABLE (WITH USER FOREIGN KEY) =====")
        for row in connection.execute(
            """SELECT o.order_id, u.user_name, o.product_name, o.amount, o.order_date
               FROM orders AS o
               JOIN users AS u ON u.user_id = o.user_id
               ORDER BY o.order_id"""
        ):
            print(*row, sep=" | ")

        print("\n===== USER ORDER SUMMARY VIEW =====")
        for row in connection.execute(
            """SELECT user_name, email, order_count, total_order_amount
               FROM user_order_summary ORDER BY user_id"""
        ):
            print(*row, sep=" | ")

        print("\nEmail index: idx_users_email")
        print("Foreign key check:", connection.execute("PRAGMA foreign_key_check").fetchall())


if __name__ == "__main__":
    main()
