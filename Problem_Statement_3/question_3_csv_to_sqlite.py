import csv
import sqlite3

# Connecting to the SQLite database
connection = sqlite3.connect("users.db")
cursor = connection.cursor()

# Create the users table if it does not already exist
cursor.execute(
    """
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        email TEXT NOT NULL UNIQUE
    )""")

# Existing users.db may already have the table without UNIQUE, so add it here
cursor.execute("CREATE UNIQUE INDEX IF NOT EXISTS idx_users_email ON users(email)")

# Read the CSV file
with open("users.csv", "r") as file:
    reader = csv.reader(file)
    next(reader)  # skip the header row

    for row in reader:
        name = row[0]
        email = row[1]

        # INSERT OR IGNORE skips a user if that email is already stored
        cursor.execute(
            "INSERT OR IGNORE INTO users (name, email) VALUES (?, ?)",
            (name, email)
        )

# Save the changes
connection.commit()

print("Users stored in database:")
for row in cursor.execute("SELECT name, email FROM users"):
    print(row[0], "-", row[1])

connection.close()
