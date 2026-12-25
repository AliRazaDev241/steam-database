import sqlite3

conn = sqlite3.connect("steam_store.db")
cursor = conn.cursor()

cursor.execute("PRAGMA foreign_keys = ON")

tables = [
    """
    CREATE TABLE IF NOT EXISTS users (
        user_id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT UNIQUE,
        email TEXT UNIQUE,
        password TEXT,
        wallet_balance REAL DEFAULT 0
    )
    """,
    """
    CREATE TABLE IF NOT EXISTS developers (
        developer_id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT UNIQUE
    )
    """,
    """
    CREATE TABLE IF NOT EXISTS publishers (
        publisher_id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT UNIQUE
    )
    """,
    """
    CREATE TABLE IF NOT EXISTS games (
        game_id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT,
        release_date TEXT,
        price REAL DEFAULT 0
    )
    """,
    """
    CREATE TABLE IF NOT EXISTS genres (
        genre_id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT UNIQUE
    )
    """,
    """
    CREATE TABLE IF NOT EXISTS game_developers (
        game_id INTEGER,
        developer_id INTEGER,
        FOREIGN KEY (game_id) REFERENCES games(game_id),
        FOREIGN KEY (developer_id) REFERENCES developers(developer_id)
    )
    """,
    """
    CREATE TABLE IF NOT EXISTS game_publishers (
        game_id INTEGER,
        publisher_id INTEGER,
        FOREIGN KEY (game_id) REFERENCES games(game_id),
        FOREIGN KEY (publisher_id) REFERENCES publishers(publisher_id)
    )
    """,
    """
    CREATE TABLE IF NOT EXISTS game_genres (
        game_id INTEGER,
        genre_id INTEGER,
        FOREIGN KEY (game_id) REFERENCES games(game_id),
        FOREIGN KEY (genre_id) REFERENCES genres(genre_id)
    )
    """,
    """
    CREATE TABLE IF NOT EXISTS achievements (
        achievement_id INTEGER PRIMARY KEY AUTOINCREMENT,
        game_id INTEGER,
        title TEXT,
        description TEXT,
        FOREIGN KEY (game_id) REFERENCES games(game_id)
    )
    """,
    """
    CREATE TABLE IF NOT EXISTS requirements (
        requirement_id INTEGER PRIMARY KEY AUTOINCREMENT,
        game_id INTEGER,
        os TEXT,
        processor TEXT,
        memory TEXT,
        graphics TEXT,
        storage TEXT,
        FOREIGN KEY (game_id) REFERENCES games(game_id)
    )
    """,
    """
    CREATE TABLE IF NOT EXISTS dlc (
        dlc_id INTEGER PRIMARY KEY AUTOINCREMENT,
        game_id INTEGER,
        title TEXT,
        price REAL DEFAULT 0,
        FOREIGN KEY (game_id) REFERENCES games(game_id)
    )
    """,
    """
    CREATE TABLE IF NOT EXISTS sales (
        sale_id INTEGER PRIMARY KEY AUTOINCREMENT,
        game_id INTEGER,
        discount INTEGER,
        start_date TEXT,
        end_date TEXT,
        FOREIGN KEY (game_id) REFERENCES games(game_id)
    )
    """,
    """
    CREATE TABLE IF NOT EXISTS friends (
        user_id INTEGER,
        friend_id INTEGER,
        status TEXT,
        FOREIGN KEY (user_id) REFERENCES users(user_id),
        FOREIGN KEY (friend_id) REFERENCES users(user_id)
    )
    """,
    """
    CREATE TABLE IF NOT EXISTS chats (
        chat_id INTEGER PRIMARY KEY AUTOINCREMENT,
        sender_id INTEGER,
        receiver_id INTEGER,
        message TEXT,
        sent_at TEXT,
        FOREIGN KEY (sender_id) REFERENCES users(user_id),
        FOREIGN KEY (receiver_id) REFERENCES users(user_id)
    )
    """,
    """
    CREATE TABLE IF NOT EXISTS library (
        library_id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER,
        FOREIGN KEY (user_id) REFERENCES users(user_id)
    )
    """,
    """
    CREATE TABLE IF NOT EXISTS library_games (
        library_id INTEGER,
        game_id INTEGER,
        playtime INTEGER DEFAULT 0,
        FOREIGN KEY (library_id) REFERENCES library(library_id),
        FOREIGN KEY (game_id) REFERENCES games(game_id)
    )
    """,
    """
    CREATE TABLE IF NOT EXISTS wishlist (
        wishlist_id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER,
        FOREIGN KEY (user_id) REFERENCES users(user_id)
    )
    """,
    """
    CREATE TABLE IF NOT EXISTS wishlist_games (
        wishlist_id INTEGER,
        game_id INTEGER,
        FOREIGN KEY (wishlist_id) REFERENCES wishlist(wishlist_id),
        FOREIGN KEY (game_id) REFERENCES games(game_id)
    )
    """,
    """
    CREATE TABLE IF NOT EXISTS ratings (
        rating_id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER,
        game_id INTEGER,
        score INTEGER,
        review TEXT,
        FOREIGN KEY (user_id) REFERENCES users(user_id),
        FOREIGN KEY (game_id) REFERENCES games(game_id)
    )
    """,
    """
    CREATE TABLE IF NOT EXISTS transaction_history (
        transaction_id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER,
        total REAL,
        created_at TEXT,
        FOREIGN KEY (user_id) REFERENCES users(user_id)
    )
    """,
    """
    CREATE TABLE IF NOT EXISTS transaction_games (
        transaction_id INTEGER,
        game_id INTEGER,
        price REAL,
        FOREIGN KEY (transaction_id) REFERENCES transaction_history(transaction_id),
        FOREIGN KEY (game_id) REFERENCES games(game_id)
    )
    """,
]

for table in tables:
    cursor.execute(table)

conn.commit()
conn.close()
print("Database created.")
