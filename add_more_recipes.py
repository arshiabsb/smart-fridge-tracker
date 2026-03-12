import sqlite3

conn = sqlite3.connect('fridge.db')
cursor = conn.cursor()

# Add a recipe that needs ingredients you don't have
cursor.execute('INSERT INTO recipes (name, instructions, prep_time) VALUES (?, ?, ?)', 
               ('Chicken Salad', 'Mix chicken with tomatoes and cheese', 15))

# Get the ID of the recipe we just added (should be 4)
recipe_id = cursor.lastrowid

# Add ingredients - including Chicken which you don't have!
cursor.execute('INSERT INTO recipe_ingredients VALUES (?, ?, ?)', (recipe_id, 'Chicken', 1))
cursor.execute('INSERT INTO recipe_ingredients VALUES (?, ?, ?)', (recipe_id, 'Tomatoes', 2))

conn.commit()
print("Added Chicken Salad recipe!")

conn.close()