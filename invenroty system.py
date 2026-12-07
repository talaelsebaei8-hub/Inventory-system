
import tkinter as tk
from tkinter import ttk, messagebox, simpledialog
import sqlite3

# COLORS
GOLD = "#fcba03"
BLUE = "#0320fc"
WHITE = "#ffffff"
DARK = "#222222"

DB = "inventory.db"


# ---------- DATABASE ----------
def connect():
    conn = sqlite3.connect(DB)

    conn.execute("""
        CREATE TABLE IF NOT EXISTS items (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            category TEXT,
            quantity INTEGER,
            location TEXT
        )
    """)

    return conn


# ---------- REFRESH TABLE ----------
def view_items(keyword=""):
    for row in tree.get_children():
        tree.delete(row)

    conn = connect()

    rows = conn.execute("""
        SELECT id, name, category, quantity, location
        FROM items
        WHERE name LIKE ?
        ORDER BY category
    """, (f"%{keyword}%",)).fetchall()

    conn.close()

    for item in rows:
        tag = "low" if item[3] <= 1 else "normal"
        tree.insert("", tk.END, values=item, tags=(tag,))


# ---------- ADD ITEM ----------
def add_item():
    window = tk.Toplevel(root)
    window.title("Add New Item")
    window.geometry("350x350")
    window.configure(bg=GOLD)

    tk.Label(
        window, text="ADD NEW ITEM",
        font=("Arial", 17, "bold"),
        bg=GOLD, fg=BLUE
    ).pack(pady=15)

    fields = {}

    labels = ["Item Name", "Category", "Quantity", "Location"]

    for label in labels:
        tk.Label(
            window, text=label,
            bg=GOLD, fg=DARK,
            font=("Arial", 11)
        ).pack()

        entry = tk.Entry(window, font=("Arial", 11))
        entry.pack(pady=5)
        fields[label] = entry

    def save_item():
        name = fields["Item Name"].get().strip()
        category = fields["Category"].get().strip()
        quantity_text = fields["Quantity"].get().strip()
        location = fields["Location"].get().strip()

        if not name or not category or not quantity_text:
            messagebox.showerror("Error", "Please fill in the required fields.")
            return

        try:
            quantity = int(quantity_text)
            if quantity < 0:
                raise ValueError
        except ValueError:
            messagebox.showerror("Error", "Quantity must be a non-negative whole number.")
            return

        conn = connect()
        conn.execute(
            """INSERT INTO items
            (name, category, quantity, location)
            VALUES (?, ?, ?, ?)""",
            (name, category, quantity, location)
        )
        conn.commit()
        conn.close()

        view_items()
        messagebox.showinfo("Success", "Item added successfully!")
        window.destroy()

    tk.Button(
        window, text="SAVE ITEM",
        command=save_item,
        bg=BLUE, fg=WHITE,
        font=("Arial", 11, "bold"),
        width=18
    ).pack(pady=15)


# ---------- UPDATE QUANTITY ----------
def update_quantity():
    selected = tree.selection()

    if not selected:
        messagebox.showwarning("Warning", "Select an item first.")
        return

    item = tree.item(selected[0])["values"]
    item_id = item[0]

    new_qty = simpledialog.askinteger(
        "Update Quantity",
        "Enter the new quantity:",
        minvalue=0
    )

    if new_qty is None:
        return

    conn = connect()
    conn.execute(
        "UPDATE items SET quantity=? WHERE id=?",
        (new_qty, item_id)
    )
    conn.commit()
    conn.close()

    view_items()
    messagebox.showinfo("Success", "Quantity updated!")


# ---------- DELETE ITEM ----------
def delete_item():
    selected = tree.selection()

    if not selected:
        messagebox.showwarning("Warning", "Select an item first.")
        return

    item = tree.item(selected[0])["values"]
    item_id = item[0]

    confirm = messagebox.askyesno(
        "Delete Item",
        "Are you sure you want to delete this item?"
    )

    if confirm:
        conn = connect()
        conn.execute(
            "DELETE FROM items WHERE id=?",
            (item_id,)
        )
        conn.commit()
        conn.close()

        view_items()
        messagebox.showinfo("Success", "Item deleted!")


# ---------- SEARCH ----------
def search_items():
    keyword = search_entry.get().strip()
    view_items(keyword)


# ---------- SHOW ALL ----------
def show_all():
    search_entry.delete(0, tk.END)
    view_items()


# ---------- MAIN WINDOW ----------
root = tk.Tk()
root.title("Inventory Management System")
root.geometry("950x600")
root.configure(bg=GOLD)


# TITLE
title = tk.Label(
    root,
    text="📦 INVENTORY MANAGEMENT SYSTEM",
    font=("Arial", 23, "bold"),
    bg=GOLD,
    fg=BLUE
)
title.pack(pady=20)


# SEARCH AREA
search_frame = tk.Frame(root, bg=GOLD)
search_frame.pack(pady=10)

search_entry = tk.Entry(
    search_frame,
    font=("Arial", 12),
    width=30
)
search_entry.pack(side=tk.LEFT, padx=5)

tk.Button(
    search_frame,
    text="SEARCH",
    command=search_items,
    bg=BLUE,
    fg=WHITE,
    font=("Arial", 10, "bold")
).pack(side=tk.LEFT, padx=5)

tk.Button(
    search_frame,
    text="SHOW ALL",
    command=show_all,
    bg=BLUE,
    fg=WHITE,
    font=("Arial", 10, "bold")
).pack(side=tk.LEFT, padx=5)


# INVENTORY TABLE
table_frame = tk.Frame(root)
table_frame.pack(padx=20, pady=15, fill=tk.BOTH, expand=True)

columns = ("ID", "Name", "Category", "Quantity", "Location")

tree = ttk.Treeview(
    table_frame,
    columns=columns,
    show="headings",
    height=12
)

for column in columns:
    tree.heading(column, text=column)
    tree.column(column, anchor="center", width=150)

tree.tag_configure("low", background="#ffcccc")
tree.tag_configure("normal", background=WHITE)

tree.pack(fill=tk.BOTH, expand=True)


# BUTTONS
button_frame = tk.Frame(root, bg=GOLD)
button_frame.pack(pady=15)

def make_button(text, command):
    return tk.Button(
        button_frame,
        text=text,
        command=command,
        bg=BLUE,
        fg=WHITE,
        font=("Arial", 11, "bold"),
        width=16,
        pady=8
    )

make_button("ADD ITEM", add_item).pack(side=tk.LEFT, padx=5)
make_button("UPDATE QUANTITY", update_quantity).pack(side=tk.LEFT, padx=5)
make_button("DELETE ITEM", delete_item).pack(side=tk.LEFT, padx=5)
make_button("REFRESH", show_all).pack(side=tk.LEFT, padx=5)
make_button("EXIT", root.destroy).pack(side=tk.LEFT, padx=5)


# START PROGRAM
view_items()
root.mainloop()
