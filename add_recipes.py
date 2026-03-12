import sqlite3

conn = sqlite3.connect('fridge.db')
cursor = conn.cursor()

# Add some sample recipes
recipes = [
    ('Omelette', 'Beat eggs, cook in pan with cheese', 10),
    ('Caprese Salad', 'Slice tomatoes and cheese, arrange on plate', 5),
    ('Scrambled Eggs', 'Beat eggs, scramble in pan', 5)
]

cursor.executemany('INSERT INTO recipes (name, instructions, prep_time) VALUES (?, ?, ?)', recipes)
conn.commit()

# Now add ingredients for each recipe
# Omelette needs: Eggs and Cheese
cursor.execute('INSERT INTO recipe_ingredients VALUES (1, "Eggs", 3)')
cursor.execute('INSERT INTO recipe_ingredients VALUES (1, "Cheese", 1)')

# Caprese Salad needs: Tomatoes and Cheese
cursor.execute('INSERT INTO recipe_ingredients VALUES (2, "Tomatoes", 2)')
cursor.execute('INSERT INTO recipe_ingredients VALUES (2, "Cheese", 1)')

# Scrambled Eggs needs: Eggs and Milk
cursor.execute('INSERT INTO recipe_ingredients VALUES (3, "Eggs", 2)')
cursor.execute('INSERT INTO recipe_ingredients VALUES (3, "Milk", 1)')

conn.commit()
print("Recipes and ingredients added!")

conn.close()