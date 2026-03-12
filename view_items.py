import sqlite3

conn = sqlite3.connect('fridge.db')
cursor = conn.cursor()

# Get all items
cursor.execute('SELECT * FROM items')
items = cursor.fetchall()

print("\n=== FRIDGE INVENTORY ===")
for item in items:
    print(f"ID: {item[0]} | Name: {item[1]} | Quantity: {item[2]} | Expires: {item[3]}")

conn.close()