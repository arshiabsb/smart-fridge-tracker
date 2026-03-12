import sqlite3
from datetime import datetime, timedelta

def view_items():
    conn = sqlite3.connect('fridge.db')
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM items')
    items = cursor.fetchall()
    
    print("\n=== FRIDGE INVENTORY ===")
    for item in items:
        print(f"ID: {item[0]} | Name: {item[1]} | Quantity: {item[2]} | Expires: {item[3]}")
    conn.close()

def add_items():
    conn = sqlite3.connect('fridge.db')
    cursor = conn.cursor()
    
    name = input("Enter item name: ")
    quantity = int(input("Enter quantity: "))
    expiry = input("Enter expiry date (YYYY-MM-DD): ")
    
    cursor.execute('INSERT INTO items (name, quantity, expiry_date) VALUES (?, ?, ?)', 
                   (name, quantity, expiry))
    conn.commit()
    print("Item added successfully!")
    conn.close()

def check_expiry():
    conn = sqlite3.connect('fridge.db')
    cursor = conn.cursor()
    
    today = datetime.now().date()
    warning_date = today + timedelta(days=3)
    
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

def suggest_recipes():
    conn = sqlite3.connect('fridge.db')
    cursor = conn.cursor()
    
    cursor.execute('SELECT id, name, instructions, prep_time FROM recipes')
    recipes = cursor.fetchall()
    
    print("\n🍳 RECIPES YOU CAN MAKE 🍳\n")
    
    for recipe in recipes:
        recipe_id = recipe[0]
        recipe_name = recipe[1]
        instructions = recipe[2]
        prep_time = recipe[3]
        
        cursor.execute('SELECT ingredient_name, quantity_needed FROM recipe_ingredients WHERE recipe_id = ?', (recipe_id,))
        needed_ingredients = cursor.fetchall()
        
        can_make = True
        missing = []
        
        for ingredient in needed_ingredients:
            ingredient_name = ingredient[0]
            quantity_needed = ingredient[1]
            
            cursor.execute('SELECT quantity FROM items WHERE name = ?', (ingredient_name,))
            result = cursor.fetchone()
            
            if result is None or result[0] < quantity_needed:
                can_make = False
                if result is None:
                    missing.append(f"{ingredient_name} (need {quantity_needed}, have 0)")
                else:
                    missing.append(f"{ingredient_name} (need {quantity_needed}, have {result[0]})")
        
        if can_make:
            print(f"✅ {recipe_name}")
            print(f"   Prep time: {prep_time} mins")
            print(f"   Instructions: {instructions}")
            print()
        else:
            print(f"❌ {recipe_name}")
            print(f"   Missing: {', '.join(missing)}")
            print()
    
    conn.close()

def remove_item():
    conn = sqlite3.connect('fridge.db')
    cursor = conn.cursor()
    
    cursor.execute('SELECT id, name, quantity FROM items')
    items = cursor.fetchall()
    
    print("\n=== CURRENT FRIDGE ITEMS ===")
    for item in items:
        print(f"{item[0]}. {item[1]} - Quantity: {item[2]}")
    
    item_id = int(input("\nEnter item ID to remove/reduce: "))
    amount = int(input("Enter quantity to remove: "))
    
    cursor.execute('SELECT quantity FROM items WHERE id = ?', (item_id,))
    result = cursor.fetchone()
    
    if result:
        current_qty = result[0]
        new_qty = current_qty - amount
        
        if new_qty <= 0:
            cursor.execute('DELETE FROM items WHERE id = ?', (item_id,))
            print("Item removed from fridge!")
        else:
            cursor.execute('UPDATE items SET quantity = ? WHERE id = ?', (new_qty, item_id))
            print(f"Quantity updated! New quantity: {new_qty}")
        
        conn.commit()
    else:
        print("Item not found!")
    
    conn.close()

# Main menu loop
while True:
    print("\n" + "="*40)
    print("SMART FRIDGE MANAGER")
    print("="*40)
    print("1. View all items")
    print("2. Add new item")
    print("3. Remove/reduce item")
    print("4. Check expiry warnings")
    print("5. Suggest recipes")
    print("6. Exit")
    print("="*40)
    
    choice = input("Enter your choice (1-6): ")
    
    if choice == '1':
        view_items()
    elif choice == '2':
        add_items()
    elif choice == '3':
        remove_item()
    elif choice == '4':
        check_expiry()
    elif choice == '5':
        suggest_recipes()
    elif choice == '6':
        print("Goodbye!")
        break
    else:
        print("Invalid choice! Please try again.")