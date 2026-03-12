import sqlite3

conn = sqlite3.connect('fridge.db')
cursor = conn.cursor()

# Show current items
cursor.execute('SELECT id, name, quantity FROM items')
items = cursor.fetchall()

print("\n=== CURRENT FRIDGE ITEMS ===")
for item in items:
    print(f"{item[0]}. {item[1]} - Quantity: {item[2]}")

# Ask user what to remove
item_id = int(input("\nEnter item ID to remove/reduce: "))
amount = int(input("Enter quantity to remove: "))

# Check current quantity
cursor.execute('SELECT quantity FROM items WHERE id = ?', (item_id,))
result = cursor.fetchone()

if result:
    current_qty = result[0]
    new_qty = current_qty - amount
    
    if new_qty <= 0:
        # Remove item completely
        cursor.execute('DELETE FROM items WHERE id = ?', (item_id,))
        print("Item removed from fridge!")
    else:
        # Just reduce quantity
        cursor.execute('UPDATE items SET quantity = ? WHERE id = ?', (new_qty, item_id))
        print(f"Quantity updated! New quantity: {new_qty}")
    
    conn.commit()
else:
    print("Item not found!")

conn.close()