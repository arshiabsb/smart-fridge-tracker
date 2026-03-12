import sqlite3

conn = sqlite3.connect('fridge.db')
cursor = conn.cursor()

# Create recipes table
cursor.execute('''
CREATE TABLE IF NOT EXISTS recipes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    instructions TEXT,
    prep_time INTEGER
)
''')

# Create a table to link recipes with ingredients
cursor.execute('''
CREATE TABLE IF NOT EXISTS recipe_ingredients (
    recipe_id INTEGER,
    ingredient_name TEXT,
    quantity_needed INTEGER,
    FOREIGN KEY (recipe_id) REFERENCES recipes(id)
)
''')

conn.commit()
print("Recipe tables created successfully!")

conn.close()