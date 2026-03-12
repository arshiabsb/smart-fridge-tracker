import tkinter as tk
from tkinter import messagebox, scrolledtext
import sqlite3
from datetime import datetime, timedelta
try:
    import PIL
except:
    print("Note: Pillow not installed, image won't load")

class CuteFridgeApp:
    def __init__(self, root):
        self.root = root
        self.root.title("🧊 Fridge Tracker")
        self.root.geometry("800x700")
        self.root.configure(bg="#1A1A2E")
        
        # Show welcome screen first
        self.show_welcome_screen()
    
    def clear_screen(self):
        """Clear everything on screen"""
        for widget in self.root.winfo_children():
            widget.destroy()
    
    def show_welcome_screen(self):
        """Dark purple welcome page"""
        self.clear_screen()
        
        # Main frame
        welcome_frame = tk.Frame(self.root, bg="#1A1A2E")
        welcome_frame.pack(fill="both", expand=True)
        
        # Add some space at top
        tk.Label(welcome_frame, text="", bg="#1A1A2E", height=2).pack()
        
        # Title in bright purple
        title = tk.Label(welcome_frame, text="FRIDGE TRACKER", 
                        font=("Comic Sans MS", 48, "bold"), 
                        bg="#1A1A2E", fg="#C77DFF")
        title.pack(pady=20)
        
        # Subtitle
        subtitle = tk.Label(welcome_frame, text="✨ Keep your food fresh & organized! ✨", 
                           font=("Comic Sans MS", 16), 
                           bg="#1A1A2E", fg="#E0AAFF")
        subtitle.pack(pady=10)
        
        # Try to load fridge image
        try:
            img = PIL.Image.open("fridge_image.png")
            img = img.resize((300, 300))
            photo = PIL.ImageTk.PhotoImage(img)
            
            img_label = tk.Label(welcome_frame, image=photo, bg="#1A1A2E")
            img_label.image = photo
            img_label.pack(pady=30)
        except:
            # If image not found, show emoji instead
            emoji_label = tk.Label(welcome_frame, text="🧊", 
                                  font=("Arial", 120), bg="#1A1A2E")
            emoji_label.pack(pady=30)
        
        # Enter button - bright purple
        enter_btn = tk.Button(welcome_frame, text="✨ ENTER ✨", 
                            font=("Comic Sans MS", 24, "bold"),
                            bg="#7B2CBF", fg="white",
                            padx=50, pady=20,
                            relief="flat",
                            cursor="hand2",
                            command=self.show_main_menu)
        enter_btn.pack(pady=30)
        
        # Hover effect
        enter_btn.bind("<Enter>", lambda e: enter_btn.config(bg="#9D4EDD"))
        enter_btn.bind("<Leave>", lambda e: enter_btn.config(bg="#7B2CBF"))
        
        # Footer
        footer = tk.Label(welcome_frame, text="🍓🥛🧀🥚🍅 Made with love 💖", 
                         font=("Comic Sans MS", 12), 
                         bg="#1A1A2E", fg="#C77DFF")
        footer.pack(side="bottom", pady=20)
    
    def show_main_menu(self):
        """Dark purple main menu"""
        self.clear_screen()
        
        # Header
        header = tk.Frame(self.root, bg="#16213E", height=100)
        header.pack(fill="x")
        header.pack_propagate(False)
        
        title = tk.Label(header, text="🧊 FRIDGE TRACKER", 
                        font=("Comic Sans MS", 32, "bold"), 
                        bg="#16213E", fg="#C77DFF")
        title.pack(pady=25)
        
        # Main content
        content = tk.Frame(self.root, bg="#1A1A2E")
        content.pack(fill="both", expand=True, padx=40, pady=40)
        
        # Button style
        btn_config = {
            "font": ("Comic Sans MS", 16, "bold"),
            "width": 25,
            "height": 2,
            "relief": "flat",
            "cursor": "hand2",
            "fg": "white"
        }
        
        # Create buttons with dark purple palette
        buttons = [
            ("🍎 View All Items", "#533483", "#6A3FA5", self.view_items),
            ("➕ Add New Item", "#7B2CBF", "#9D4EDD", self.add_item),
            ("➖ Remove Item", "#C77DFF", "#D69EFF", self.remove_item),
            ("⚠️ Expiry Warning", "#E0AAFF", "#E9C5FF", self.check_expiry),
            ("🗑️ Expired Items", "#533483", "#6A3FA5", self.show_expired),
            ("🍳 Suggest Recipes", "#7B2CBF", "#9D4EDD", self.suggest_recipes),
        ]
        
        for text, color, hover_color, command in buttons:
            btn = tk.Button(content, text=text, bg=color, command=command, **btn_config)
            btn.pack(pady=10)
            
            # Add hover effect
            btn.bind("<Enter>", lambda e, b=btn, c=hover_color: b.config(bg=c))
            btn.bind("<Leave>", lambda e, b=btn, c=color: b.config(bg=c))
    
    def get_food_emoji(self, name):
        """Get emoji for food item"""
        emoji_map = {
            "Milk": "🥛", "Eggs": "🥚", "Cheese": "🧀", 
            "Tomatoes": "🍅", "Chicken": "🍗", "Bread": "🍞",
            "Butter": "🧈", "Apple": "🍎", "Banana": "🍌",
            "Carrot": "🥕", "Lettuce": "🥬", "Yogurt": "🥛",
            "Strawberry": "🍓", "Orange": "🍊", "Grape": "🍇",
            "Potato": "🥔", "Onion": "🧅", "Garlic": "🧄",
            "Pasta": "🍝", "Rice": "🍚", "Fish": "🐟",
            "Beef": "🥩", "Pork": "🥓", "Mushroom": "🍄"
        }
        return emoji_map.get(name, "🍴")
    
    def view_items(self):
        """View all items with dark theme"""
        self.clear_screen()
        self.add_back_button()
        
        title = tk.Label(self.root, text="🍎 Your Fridge Items", 
                        font=("Comic Sans MS", 24, "bold"), 
                        bg="#1A1A2E", fg="#C77DFF")
        title.pack(pady=20)
        
        conn = sqlite3.connect('fridge.db')
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM items')
        items = cursor.fetchall()
        conn.close()
        
        if items:
            # Create scrollable frame
            canvas = tk.Canvas(self.root, bg="#1A1A2E", highlightthickness=0)
            scrollbar = tk.Scrollbar(self.root, orient="vertical", command=canvas.yview)
            items_frame = tk.Frame(canvas, bg="#1A1A2E", padx=30, pady=20)
            
            items_frame.bind(
                "<Configure>",
                lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
            )
            
            canvas.create_window((0, 0), window=items_frame, anchor="nw")
            canvas.configure(yscrollcommand=scrollbar.set)
            
            for item in items:
                item_id, name, qty, expiry = item
                emoji = self.get_food_emoji(name)
                
                # Create card for each item
                card = tk.Frame(items_frame, bg="#533483", padx=20, pady=15)
                card.pack(fill="x", pady=8)
                
                item_text = f"{emoji} {name}"
                name_label = tk.Label(card, text=item_text, 
                                     font=("Comic Sans MS", 14, "bold"), 
                                     bg="#533483", fg="#E0AAFF")
                name_label.pack(anchor="w")
                
                details_text = f"Quantity: {qty} | Expires: {expiry}"
                details_label = tk.Label(card, text=details_text, 
                                        font=("Comic Sans MS", 11), 
                                        bg="#533483", fg="#C77DFF")
                details_label.pack(anchor="w")
            
            canvas.pack(side="left", fill="both", expand=True, padx=40, pady=20)
            scrollbar.pack(side="right", fill="y")
        else:
            no_items = tk.Label(self.root, text="Your fridge is empty! 😢\nAdd some items to get started!", 
                              font=("Comic Sans MS", 16), 
                              bg="#1A1A2E", fg="#C77DFF")
            no_items.pack(pady=40)
    
    def add_item(self):
        """Add new item with dark theme"""
        self.clear_screen()
        self.add_back_button()
        
        title = tk.Label(self.root, text="➕ Add New Item", 
                        font=("Comic Sans MS", 24, "bold"), 
                        bg="#1A1A2E", fg="#7B2CBF")
        title.pack(pady=20)
        
        # Input form
        form = tk.Frame(self.root, bg="#16213E", padx=40, pady=30)
        form.pack(pady=20)
        
        tk.Label(form, text="Item Name:", font=("Comic Sans MS", 14), 
                bg="#16213E", fg="#E0AAFF").grid(row=0, column=0, pady=15, sticky="w")
        name_entry = tk.Entry(form, font=("Comic Sans MS", 12), width=25, bg="#1A1A2E", fg="white", insertbackground="white")
        name_entry.grid(row=0, column=1, pady=15, padx=10)
        
        tk.Label(form, text="Quantity:", font=("Comic Sans MS", 14), 
                bg="#16213E", fg="#E0AAFF").grid(row=1, column=0, pady=15, sticky="w")
        qty_entry = tk.Entry(form, font=("Comic Sans MS", 12), width=25, bg="#1A1A2E", fg="white", insertbackground="white")
        qty_entry.grid(row=1, column=1, pady=15, padx=10)
        
        tk.Label(form, text="Expiry (YYYY-MM-DD):", font=("Comic Sans MS", 14), 
                bg="#16213E", fg="#E0AAFF").grid(row=2, column=0, pady=15, sticky="w")
        expiry_entry = tk.Entry(form, font=("Comic Sans MS", 12), width=25, bg="#1A1A2E", fg="white", insertbackground="white")
        expiry_entry.grid(row=2, column=1, pady=15, padx=10)
        
        # Helpful hint
        hint = tk.Label(self.root, text="💡 Tip: Use names like Milk, Eggs, Cheese to get cute emojis!", 
                       font=("Comic Sans MS", 10), 
                       bg="#1A1A2E", fg="#C77DFF")
        hint.pack(pady=10)
        
        def save():
            name = name_entry.get()
            qty = qty_entry.get()
            expiry = expiry_entry.get()
            
            if name and qty and expiry:
                try:
                    conn = sqlite3.connect('fridge.db')
                    cursor = conn.cursor()
                    cursor.execute('INSERT INTO items (name, quantity, expiry_date) VALUES (?, ?, ?)',
                                 (name, int(qty), expiry))
                    conn.commit()
                    conn.close()
                    
                    emoji = self.get_food_emoji(name)
                    messagebox.showinfo("Success! 🎉", f"{emoji} {name} added to your fridge!")
                    self.show_main_menu()
                except Exception as e:
                    messagebox.showerror("Oops! 😅", f"Error: {e}")
            else:
                messagebox.showwarning("Missing Info! ⚠️", "Please fill all fields!")
        
        save_btn = tk.Button(self.root, text="💾 Save Item", command=save,
                           bg="#7B2CBF", fg="white", font=("Comic Sans MS", 14, "bold"),
                           padx=40, pady=15, relief="flat", cursor="hand2")
        save_btn.pack(pady=20)
        
        # Hover
        save_btn.bind("<Enter>", lambda e: save_btn.config(bg="#9D4EDD"))
        save_btn.bind("<Leave>", lambda e: save_btn.config(bg="#7B2CBF"))
    
    def remove_item(self):
        """Remove or reduce item with dark theme"""
        self.clear_screen()
        self.add_back_button()
        
        title = tk.Label(self.root, text="➖ Remove Item", 
                        font=("Comic Sans MS", 24, "bold"), 
                        bg="#1A1A2E", fg="#C77DFF")
        title.pack(pady=20)
        
        conn = sqlite3.connect('fridge.db')
        cursor = conn.cursor()
        cursor.execute('SELECT id, name, quantity FROM items')
        items = cursor.fetchall()
        conn.close()
        
        if not items:
            no_items = tk.Label(self.root, text="No items to remove! 😊", 
                              font=("Comic Sans MS", 16), 
                              bg="#1A1A2E", fg="#C77DFF")
            no_items.pack(pady=40)
            return
        
        # Show items
        items_display = tk.Frame(self.root, bg="#16213E", padx=20, pady=20)
        items_display.pack(pady=20, padx=40)
        
        tk.Label(items_display, text="Select an item to remove:", 
                font=("Comic Sans MS", 12, "bold"), 
                bg="#16213E", fg="#E0AAFF").pack(pady=10)
        
        for item in items:
            emoji = self.get_food_emoji(item[1])
            text = f"ID {item[0]}: {emoji} {item[1]} (Qty: {item[2]})"
            label = tk.Label(items_display, text=text, 
                           font=("Comic Sans MS", 11), 
                           bg="#16213E", fg="#C77DFF", pady=3)
            label.pack(anchor="w")
        
        # Input form
        form = tk.Frame(self.root, bg="#533483", padx=30, pady=20)
        form.pack(pady=20)
        
        tk.Label(form, text="Item ID:", font=("Comic Sans MS", 12), 
                bg="#533483", fg="white").grid(row=0, column=0, pady=10, padx=10, sticky="w")
        id_entry = tk.Entry(form, font=("Comic Sans MS", 11), width=15, bg="#1A1A2E", fg="white", insertbackground="white")
        id_entry.grid(row=0, column=1, pady=10)
        
        tk.Label(form, text="Remove Qty:", font=("Comic Sans MS", 12), 
                bg="#533483", fg="white").grid(row=1, column=0, pady=10, padx=10, sticky="w")
        qty_entry = tk.Entry(form, font=("Comic Sans MS", 11), width=15, bg="#1A1A2E", fg="white", insertbackground="white")
        qty_entry.grid(row=1, column=1, pady=10)
        
        def remove():
            try:
                item_id = int(id_entry.get())
                amount = int(qty_entry.get())
                
                conn = sqlite3.connect('fridge.db')
                cursor = conn.cursor()
                cursor.execute('SELECT name, quantity FROM items WHERE id = ?', (item_id,))
                result = cursor.fetchone()
                
                if result:
                    item_name = result[0]
                    current_qty = result[1]
                    new_qty = current_qty - amount
                    
                    emoji = self.get_food_emoji(item_name)
                    
                    if new_qty <= 0:
                        cursor.execute('DELETE FROM items WHERE id = ?', (item_id,))
                        messagebox.showinfo("Removed! 🗑️", f"{emoji} {item_name} removed from fridge!")
                    else:
                        cursor.execute('UPDATE items SET quantity = ? WHERE id = ?', (new_qty, item_id))
                        messagebox.showinfo("Updated! ✅", f"{emoji} {item_name} quantity reduced to {new_qty}!")
                    
                    conn.commit()
                    conn.close()
                    self.show_main_menu()
                else:
                    messagebox.showerror("Error! ❌", "Item ID not found!")
                    conn.close()
            except ValueError:
                messagebox.showerror("Error! ❌", "Please enter valid numbers!")
        
        remove_btn = tk.Button(self.root, text="🗑️ Remove", command=remove,
                             bg="#C77DFF", fg="white", font=("Comic Sans MS", 13, "bold"),
                             padx=30, pady=12, relief="flat", cursor="hand2")
        remove_btn.pack(pady=15)
        
        remove_btn.bind("<Enter>", lambda e: remove_btn.config(bg="#D69EFF"))
        remove_btn.bind("<Leave>", lambda e: remove_btn.config(bg="#C77DFF"))
    
    def check_expiry(self):
        """Check items expiring soon with dark theme"""
        self.clear_screen()
        self.add_back_button()
        
        title = tk.Label(self.root, text="⚠️ Expiry Warnings", 
                        font=("Comic Sans MS", 24, "bold"), 
                        bg="#1A1A2E", fg="#E0AAFF")
        title.pack(pady=20)
        
        today = datetime.now().date()
        warning_date = today + timedelta(days=3)
        
        conn = sqlite3.connect('fridge.db')
        cursor = conn.cursor()
        cursor.execute('''
        SELECT name, quantity, expiry_date 
        FROM items 
        WHERE expiry_date <= ? AND expiry_date >= ?
        ''', (warning_date.strftime('%Y-%m-%d'), today.strftime('%Y-%m-%d')))
        
        expiring = cursor.fetchall()
        conn.close()
        
        if expiring:
            warning_frame = tk.Frame(self.root, bg="#533483", padx=30, pady=20)
            warning_frame.pack(pady=20, padx=40)
            
            tk.Label(warning_frame, text="⚠️ These items are expiring within 3 days:", 
                    font=("Comic Sans MS", 13, "bold"), 
                    bg="#533483", fg="#E0AAFF").pack(pady=10)
            
            for item in expiring:
                emoji = self.get_food_emoji(item[0])
                text = f"{emoji} {item[0]} (Qty: {item[1]}) - Expires: {item[2]}"
                label = tk.Label(warning_frame, text=text, 
                               font=("Comic Sans MS", 12), 
                               bg="#533483", fg="#C77DFF", pady=5)
                label.pack(anchor="w")
        else:
            good_news = tk.Label(self.root, text="✅ Nothing expiring soon!\nYou're all good! 💚", 
                               font=("Comic Sans MS", 18), 
                               bg="#1A1A2E", fg="#7B2CBF")
            good_news.pack(pady=60)
    
    def show_expired(self):
        """Show already expired items with dark theme"""
        self.clear_screen()
        self.add_back_button()
        
        title = tk.Label(self.root, text="🗑️ Expired Items", 
                        font=("Comic Sans MS", 24, "bold"), 
                        bg="#1A1A2E", fg="#C77DFF")
        title.pack(pady=20)
        
        today = datetime.now().date()
        
        conn = sqlite3.connect('fridge.db')
        cursor = conn.cursor()
        cursor.execute('''
        SELECT name, quantity, expiry_date 
        FROM items 
        WHERE expiry_date < ?
        ''', (today.strftime('%Y-%m-%d'),))
        
        expired = cursor.fetchall()
        conn.close()
        
        if expired:
            expired_frame = tk.Frame(self.root, bg="#533483", padx=30, pady=20)
            expired_frame.pack(pady=20, padx=40)
            
            tk.Label(expired_frame, text="❌ These items have already expired:", 
                    font=("Comic Sans MS", 13, "bold"), 
                    bg="#533483", fg="#E0AAFF").pack(pady=10)
            
            for item in expired:
                emoji = self.get_food_emoji(item[0])
                text = f"{emoji} {item[0]} (Qty: {item[1]}) - Expired: {item[2]}"
                label = tk.Label(expired_frame, text=text, 
                               font=("Comic Sans MS", 12), 
                               bg="#533483", fg="#C77DFF", pady=5)
                label.pack(anchor="w")
            
            # Suggestion
            suggestion = tk.Label(self.root, text="💡 Tip: Remove these items to keep your fridge fresh!", 
                                font=("Comic Sans MS", 11), 
                                bg="#1A1A2E", fg="#E0AAFF")
            suggestion.pack(pady=15)
        else:
            good_news = tk.Label(self.root, text="✅ No expired items!\nYour fridge is fresh! 🎉", 
                               font=("Comic Sans MS", 18), 
                               bg="#1A1A2E", fg="#7B2CBF")
            good_news.pack(pady=60)
    
    def suggest_recipes(self):
        """Suggest recipes with dark theme"""
        self.clear_screen()
        self.add_back_button()
        
        title = tk.Label(self.root, text="🍳 Recipe Suggestions", 
                        font=("Comic Sans MS", 24, "bold"), 
                        bg="#1A1A2E", fg="#C77DFF")
        title.pack(pady=20)
        
        conn = sqlite3.connect('fridge.db')
        cursor = conn.cursor()
        
        cursor.execute('SELECT id, name, instructions, prep_time FROM recipes')
        recipes = cursor.fetchall()
        
        if not recipes:
            no_recipes = tk.Label(self.root, text="No recipes available yet! 😅\nAdd some recipes to the database!", 
                                font=("Comic Sans MS", 14), 
                                bg="#1A1A2E", fg="#C77DFF")
            no_recipes.pack(pady=40)
            conn.close()
            return
        
        # Scrollable area
        canvas = tk.Canvas(self.root, bg="#1A1A2E", highlightthickness=0)
        scrollbar = tk.Scrollbar(self.root, orient="vertical", command=canvas.yview)
        recipe_container = tk.Frame(canvas, bg="#1A1A2E")
        
        recipe_container.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )
        
        canvas.create_window((0, 0), window=recipe_container, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        
        for recipe in recipes:
            recipe_id = recipe[0]
            recipe_name = recipe[1]
            instructions = recipe[2]
            prep_time = recipe[3]
            
            cursor.execute('SELECT ingredient_name, quantity_needed FROM recipe_ingredients WHERE recipe_id = ?', 
                         (recipe_id,))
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
                        missing.append(f"{ingredient_name} (need {quantity_needed})")
                    else:
                        missing.append(f"{ingredient_name} (need {quantity_needed}, have {result[0]})")
            
            # Recipe card
            if can_make:
                card_color = "#7B2CBF"
                status = "✅ You can make this!"
                status_emoji = "🎉"
            else:
                card_color = "#533483"
                status = f"Missing: {', '.join(missing)}"
                status_emoji = "❌"
            
            recipe_card = tk.Frame(recipe_container, bg=card_color, padx=20, pady=15)
            recipe_card.pack(pady=10, padx=30, fill="x")
            
            name_label = tk.Label(recipe_card, text=f"🍳 {recipe_name}", 
                                font=("Comic Sans MS", 15, "bold"), 
                                bg=card_color, fg="#E0AAFF")
            name_label.pack(anchor="w")
            
            time_label = tk.Label(recipe_card, text=f"⏱️ {prep_time} mins", 
                                font=("Comic Sans MS", 11), 
                                bg=card_color, fg="#C77DFF")
            time_label.pack(anchor="w", pady=3)
            
            status_label = tk.Label(recipe_card, text=f"{status_emoji} {status}", 
                                  font=("Comic Sans MS", 11, "bold"), 
                                  bg=card_color, fg="white")
            status_label.pack(anchor="w", pady=5)
            
            if can_make:
                inst_label = tk.Label(recipe_card, text=f"📝 {instructions}", 
                                    font=("Comic Sans MS", 10), 
                                    bg=card_color, fg="#C77DFF", wraplength=600)
                inst_label.pack(anchor="w", pady=5)
        
        conn.close()
        
        canvas.pack(side="left", fill="both", expand=True, padx=20, pady=20)
        scrollbar.pack(side="right", fill="y", pady=20)
    
    def add_back_button(self):
        """Add a back button at the bottom"""
        back_btn = tk.Button(self.root, text="⬅️ Back to Menu", 
                           command=self.show_main_menu,
                           bg="#533483", fg="white", 
                           font=("Comic Sans MS", 12, "bold"),
                           padx=30, pady=10, relief="flat", cursor="hand2")
        back_btn.pack(side="bottom", pady=20)
        
        # Hover effect
        back_btn.bind("<Enter>", lambda e: back_btn.config(bg="#6A3FA5"))
        back_btn.bind("<Leave>", lambda e: back_btn.config(bg="#533483"))


# Run the app
if __name__ == "__main__":
    root = tk.Tk()
    app = CuteFridgeApp(root)
    root.mainloop()