import sqlite3

# Connect to database (creates it if it doesn't exist)
conn = sqlite3.connect('fridge.db')
cursor = conn.cursor()

# Create a table for fridge items
cursor.execute('''
CREATE TABLE IF NOT EXISTS items (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    quantity INTEGER,
    expiry_date TEXT
)
''')

# Save changes
conn.commit()

print("Database created successfully!")

# Close connection
conn.close()