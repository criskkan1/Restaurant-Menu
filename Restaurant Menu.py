import tkinter as tk
from tkinter import messagebox

# Main window
root = tk.Tk()
root.geometry("700x750")
root.title("Restaurant Menu")

# Header
tk.Label(
    root,
    text="Welcome to Home Food Restaurant",
    bg="green",
    fg="white",
    width=30,
    font=("bold", 20)
).place(x=68, y=20)

# Menu title
tk.Label(
    root,
    text="Menu",
    bg="green",
    fg="white",
    width=20,
    font=("bold", 16)
).place(x=80, y=120)

# Menu items
menu_items = [
("Breakfast = $10", 180),
("Lunch = $20", 205),

("Dinner = $30", 230),
("Soda = $2", 255),
("Juice = $5", 280),
]

for item, y in menu_items:
    tk.Label(
        root,
        text=item,
        width=20,
        font=("bold", 13),
        fg="black"
    ).place(x=55, y=y)

# ---- Customer Information ----
tk.Label(
    root,
    text="Customer Information",
    bg="green",
    fg="white",
    width=25,
    font=("bold", 16)
).place(x=60, y=320)

# Name
tk.Label(root, text="Name", font=("bold", 13), fg="blue").place(x=44, y=370)
name_entry = tk.Entry(root, bg="lightyellow")
name_entry.place(x=200, y=370)

# Phone Number
tk.Label(root, text="Phone Number", font=("bold", 13), fg="blue").place(x=44, y=395)
phone_entry = tk.Entry(root, bg="lightyellow")
phone_entry.place(x=200, y=395)

# ---- Order Section ----
tk.Label(
    root,
    text="Place Order",
    bg="green",
    fg="white",
    width=20,
    font=("bold", 16)
).place(x=80, y=430)

# Food input
tk.Label(root, text="Food", font=("bold", 13), fg="blue").place(x=44, y=480)
food_entry = tk.Entry(root, bg="lightyellow")
food_entry.place(x=200, y=480)

# Drink input
tk.Label(root, text="Drink", font=("bold", 13), fg="blue").place(x=44, y=505)
drink_entry = tk.Entry(root, bg="lightyellow")
drink_entry.place(x=200, y=505)

# Prices
food_prices = {
    "Breakfast": 10,
    "Lunch": 20,
    "Dinner": 30
}

drink_prices = {
    "Soda": 2,
    "Juice": 5
}

# Calculate total
def calculate_total():
    name = name_entry.get().strip()
    phone = phone_entry.get().strip()
    food = food_entry.get().title().strip()
    drink = drink_entry.get().title().strip()

    # Validate customer info
    if not name:
        messagebox.showerror("Error", "Please enter customer name.")
        return

    if not phone.isdigit() or len(phone) != 10:
        messagebox.showerror("Error", "Phone number must be 10 digits.")
        return

    # Validate order
    if food not in food_prices or drink not in drink_prices:
        messagebox.showerror(
            "Invalid Selection",
            "Valid Food: Breakfast, Lunch, Dinner\n"
            "Valid Drink: Soda, Juice"
        )
        return

    total = food_prices[food] + drink_prices[drink]
    total_entry.delete(0, tk.END)
    total_entry.insert(0, f"${total}")

    messagebox.showinfo(
        "Order Confirmed",
        f"Customer: {name}\nPhone: {phone}\nTotal Bill: ${total}"
    )

# Total button
tk.Button(
    root,
    text="Total",
    command=calculate_total,
    width=20,
    font=("bold", 13),
    fg="blue"
).place(x=100, y=540)

# Total display
tk.Label(root, text="Total", font=("bold", 13), fg="blue").place(x=42, y=590)
total_entry = tk.Entry(root, bg="lightyellow")
total_entry.place(x=170, y=590)

# Run app
root.mainloop()