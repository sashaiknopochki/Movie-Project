import json
import sqlite3

# 1. Define the file names
JSON_FILE = 'movies.json'
DATABASE_FILE = 'movies.sqlite3'

# 2. Connect to SQLite database (creates the file if it doesn't exist)
conn = sqlite3.connect(DATABASE_FILE)
cursor = conn.cursor()

# 3. Create the table structure
# The table will have Title, Rating, and Year columns.
# We drop the table first in case you run the script multiple times.
cursor.execute("DROP TABLE IF EXISTS movies")
cursor.execute("""
               CREATE TABLE movies
               (
                   title  TEXT PRIMARY KEY,
                   rating REAL,
                   year   INTEGER
               )
               """)

# 4. Read and load data from the JSON file
try:
    with open(JSON_FILE, 'r') as f:
        # The JSON data is a dictionary where keys are movie titles
        data = json.load(f)
except FileNotFoundError:
    print(f"Error: {JSON_FILE} not found.")
    exit()

# 5. Prepare the SQL INSERT statement
# We use named placeholders (:title, :rating, :year) for safety (preventing SQL injection)
insert_sql = "INSERT INTO movies (title, rating, year) VALUES (:title, :rating, :year)"

# 6. Iterate through the JSON data and insert into the database
records_to_insert = []
# The JSON structure is {'Title': {'rating': 9.5, 'year': 1994}, ...}
for title, attributes in data.items():
    # Create a dictionary for each record that matches the SQL placeholders
    record = {
        'title': title,
        'rating': attributes['rating'],
        'year': attributes['year']
    }
    records_to_insert.append(record)

# Use cursor.executemany for efficiency when inserting multiple records
cursor.executemany(insert_sql, records_to_insert)

# 7. Commit changes and close the connection
conn.commit()
conn.close()

print(f"Successfully converted {len(records_to_insert)} movies from {JSON_FILE} into {DATABASE_FILE}.")