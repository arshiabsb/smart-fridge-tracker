import sqlite3

# Connect to the database
conn = sqlite3.connect('fridge.db')
cursor = conn.cursor()

# Add some items
items_to_add = [
    ('Milk', 2, '2026-01-15'),
    ('Eggs', 12, '2026-01-20'),
    ('Cheese', 1, '2026-01-25'),
    ('Tomatoes', 5, '2026-01-12')
]

cursor.executemany('INSERT INTO items (name, quantity, expiry_date) VALUES (?, ?, ?)', items_to_add)

conn.commit()
print(f"Added {cursor.rowcount} items to the fridge!")

conn.close()
