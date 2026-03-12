import sqlite3
from datetime import datetime, timedelta

conn = sqlite3.connect('fridge.db')
cursor = conn.cursor()

# Get today's date and 3 days from now
today = datetime.now().date()
warning_date = today + timedelta(days=3)

# Find items expiring in the next 3 days
cursor.execute('''
SELECT name, quantity, expiry_date 
FROM items 
WHERE expiry_date <= ? AND expiry_date >= ?
''', (warning_date.strftime('%Y-%m-%d'), today.strftime('%Y-%m-%d')))

expiring_items = cursor.fetchall()

print("\n⚠️  EXPIRY WARNINGS ⚠️")
if expiring_items:
    for item in expiring_items:
        print(f"- {item[0]}: {item[1]} left, expires on {item[2]}")
else:
    print("Nothing expiring soon!")

conn.close()
