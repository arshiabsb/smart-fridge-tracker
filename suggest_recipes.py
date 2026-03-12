import sqlite3

conn = sqlite3.connect('fridge.db')
cursor = conn.cursor()

# Get all recipes
cursor.execute('SELECT id, name, instructions, prep_time FROM recipes')
recipes = cursor.fetchall()

print("\n🍳 RECIPES YOU CAN MAKE 🍳\n")

for recipe in recipes:
    recipe_id = recipe[0]
    recipe_name = recipe[1]
    instructions = recipe[2]
    prep_time = recipe[3]
    
    # Get ingredients needed for this recipe
    cursor.execute('SELECT ingredient_name, quantity_needed FROM recipe_ingredients WHERE recipe_id = ?', (recipe_id,))
    needed_ingredients = cursor.fetchall()
    
    # Check if we have all ingredients
    can_make = True
    missing = []
    
    for ingredient in needed_ingredients:
        ingredient_name = ingredient[0]
        quantity_needed = ingredient[1]
        
        # Check if we have this ingredient in fridge
        cursor.execute('SELECT quantity FROM items WHERE name = ?', (ingredient_name,))
        result = cursor.fetchone()
        
        if result is None or result[0] < quantity_needed:
            can_make = False
            if result is None:
                missing.append(f"{ingredient_name} (need {quantity_needed}, have 0)")
            else:
                missing.append(f"{ingredient_name} (need {quantity_needed}, have {result[0]})")
    
    # Display result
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