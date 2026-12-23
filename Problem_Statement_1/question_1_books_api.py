import requests
import sqlite3

API_URL = "https://openlibrary.org/search.json"
params = {
    "q": "python",
    "fields": "title,author_name,first_publish_year,key",
    "limit": 10
}

try:
    response = requests.get(API_URL, params=params, timeout=15)
except requests.exceptions.RequestException:
    print("Could not connect to the API")
    response = None

if response is not None:
    if response.status_code != 200:
        print("Failed to fetch books. Status Code:", response.status_code)
    else:
        print("Status Code:", response.status_code)

        try:
            data = response.json()
        except ValueError:
            print("Invalid JSON response received")
            exit()

        books = data.get("docs", [])

        conn = sqlite3.connect("books.db")
        cur = conn.cursor()

        # Open Library key is unique, so running this again will not duplicate rows
        cur.execute("""
            CREATE TABLE IF NOT EXISTS books (
                book_id TEXT PRIMARY KEY NOT NULL,
                title TEXT,
                author TEXT,
                year INTEGER
            )
        """)

        for book in books:
            book_id = book.get("key")

            if not book_id:
                continue

            title = book.get("title") or "Unknown"

            authors = book.get("author_name") or []

            if isinstance(authors, list):
                author = ", ".join(str(name) for name in authors if name)
            else:
                author = str(authors) if authors else "Unknown"

            if not author:
                author = "Unknown"

            year = book.get("first_publish_year")

            cur.execute(
                "INSERT OR IGNORE INTO books (book_id, title, author, year) VALUES (?, ?, ?, ?)",
                (book_id, title, author, year)
            )

        conn.commit()

        print("\nBooks stored in database:\n")
        for title, author, year in cur.execute("SELECT title, author, year FROM books"):
            print("Title:", title)
            print("Author:", author)
            print("Publication Year:", year if year else "Unknown")
            print("-" * 40)

        conn.close()
