# Database Layer for Spendly
# Contains:
#   get_db()   — returns SQLite connection with row_factory and foreign keys enabled
#   init_db()  — creates all tables using CREATE TABLE IF NOT EXISTS
#   seed_db()  — inserts sample data for development

import sqlite3
from pathlib import Path

# Database configuration
DB_PATH = Path(__file__).parent / "expense_tracker.db"

def get_db():
    """Returns a SQLite connection with row_factory and foreign keys enabled."""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn

def init_db():
    """Creates all database tables using CREATE TABLE IF NOT EXISTS."""
    conn = get_db()
    # Users table
    conn.execute("""
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        email TEXT NOT NULL UNIQUE,
        password_hash TEXT NOT NULL
    )
    """)
    # Expenses table
    conn.execute("""
    CREATE TABLE IF NOT EXISTS expenses (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER NOT NULL,
        category TEXT NOT NULL,
        amount REAL NOT NULL,
        description TEXT,
        date TEXT NOT NULL,
        FOREIGN KEY (user_id) REFERENCES users (id) ON DELETE CASCADE
    )
    """)
    conn.commit()
    conn.close()

def seed_db():
    """Inserts sample data for development."""
    conn = get_db()

    # Insert sample users (password hashes would be generated in real app)
    conn.execute("""
    INSERT OR IGNORE INTO users (name, email, password_hash) VALUES
    ('Test User', 'test@example.com', 'pbkdf2:sha256:260000$XyZ123$abc123'),
    ('Sample User', 'sample@example.com', 'pbkdf2:sha256:260000$Abc123$def456')
    """)

    # Insert sample expenses
    conn.execute("""
    INSERT OR IGNORE INTO expenses (user_id, category, amount, description, date) VALUES
    (1, 'Bills', 1500.00, 'Monthly rent', '2026-01-01'),
    (1, 'Food', 300.50, 'Grocery shopping', '2026-01-15'),
    (1, 'Transport', 120.75, 'Public transit', '2026-01-20'),
    (2, 'Health', 200.00, 'Doctor visit', '2026-01-10'),
    (2, 'Food', 45.25, 'Lunch out', '2026-01-18')
    """)

    conn.commit()
    conn.close()