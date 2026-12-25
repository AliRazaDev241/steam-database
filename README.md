# Steam Database (CS50 SQL)

This is my **CS50 SQL** project where I designed a **relational database** from scratch for a Steam-like store.

I made this a bit late, but it was also a really important “early foundation” project for me: I used **Steam Store** as the candidate domain, learned how to model entities + relationships properly, and built the basics that later helped me in bigger projects (first major one: **RISCO**, where I worked with **Oracle** and designed the DB structure there too).

---

## What’s inside

- **`db.py`**: creates the SQLite schema (tables + foreign keys)
- **`steam_store.db`**: the resulting SQLite database file
- **ER diagrams**:
  - `steam_ER_diagram.png`
  - `er diagram steam.png`
  - `mermaid-diagram-2025-04-04-213951.png`

Note: this repository version includes the schema + diagram artifacts. The included `steam_store.db` in this archive doesn’t come with populated sample rows.

---

## Database design (high level)

### Core entities

- **`games`**: the main game records
- **`users`**: accounts (username, email, wallet balance)

### Lookup / classification

- **`genres`**
- **`developers`**
- **`publishers`**
- **`requirements`** (OS/CPU/RAM/GPU/storage-style requirements)

### Many-to-many relationships

To keep the model normalized, I used join tables for relationships that can involve multiple rows on both sides:

- `game_genres` (games ↔ genres)
- `game_developers` (games ↔ developers)
- `game_publishers` (games ↔ publishers)
- `library_games` (users’ library ↔ games)
- `wishlist_games` (users’ wishlist ↔ games)

### Commerce + interactions

- **Sales / pricing**: `sales` (game discounts + dates)
- **Transactions**: `transaction_history` + `transaction_games`
- **Ratings & reviews**: `ratings`
- **Chats**: `chats`
- **Social graph**: `friends`

---

## Schema overview

The full schema is defined in `db.py`.

Key tables:

- `games(game_id, title, release_date, price)`
- `users(user_id, username, email, password, wallet_balance)`
- `genres(genre_id, name)`
- `developers(developer_id, name)`
- `publishers(publisher_id, name)`
- `achievements(achievement_id, game_id, title, description)`
- `dlc(dlc_id, game_id, title, price)`
- `requirements(requirement_id, game_id, os, processor, memory, graphics, storage)`
- `ratings(rating_id, user_id, game_id, score, review)`
- `library(library_id, user_id)`
- `wishlist(wishlist_id, user_id)`
- `transaction_history(transaction_id, user_id, total, created_at)`

(Every relationship is enforced using **foreign keys** where appropriate.)

---

## ER diagram

You can view the diagrams directly in GitHub:

- `steam_ER_diagram.png`
- `er diagram steam.png`
- `mermaid-diagram-2025-04-04-213951.png`

---

## How to recreate the database (optional)

1. Go to this folder
2. Run:

```bash
python3 db.py
```

That will (re)create `steam_store.db` using the table definitions in `db.py`.

---

## Why this project mattered to me

This project was the moment I finally understood what “database design” really meant in practice: picking the right entities, normalizing relationships, and wiring foreign keys so the schema matches the real-world constraints.

It also directly set me up for later work, especially **RISCO**, where I designed and modeled another database (this time with **Oracle**). 
