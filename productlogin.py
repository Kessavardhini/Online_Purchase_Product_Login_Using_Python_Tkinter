import tkinter as tk
from tkinter import messagebox


users = {"admin": "admin123"}
products = [
    {"name": "Laptop", "price": 999.99},
    {"name": "Smartphone", "price": 499.99},
    {"name": "Headphones", "price": 89.99},
    {"name": "Smartwatch", "price": 199.99},
]
cart = []
current_user = None

def process():
    login_win = tk.Tk()
    login_win.title("Login / Signup")
    login_win.geometry("300x200")

    def login():
        user = entry_user.get()
        pwd = entry_pass.get()
        if user in users and users[user] == pwd:
            global current_user
            current_user = user
            messagebox.showinfo("Welcome", f"Logged in as {user}")
            login_win.destroy()
            open_store()
        else:
            messagebox.showerror("Login Failed", "Invalid credentials")

    def signup():
        user = entry_user.get()
        pwd = entry_pass.get()
        if user in users:
            messagebox.showerror("Signup Failed", "Username already exists")
        else:
            users[user] = pwd
            messagebox.showinfo("Success", "Account created successfully!")

    tk.Label(login_win, text="Username").pack(pady=5)
    entry_user = tk.Entry(login_win)
    entry_user.pack()

    tk.Label(login_win, text="Password").pack(pady=5)
    entry_pass = tk.Entry(login_win, show="*")
    entry_pass.pack()

    tk.Button(login_win, text="Login", command=login).pack(pady=5)
    tk.Button(login_win, text="Sign Up", command=signup).pack(pady=5)

    login_win.mainloop()


def open_store():
    store = tk.Tk()
    store.title("E-Marketplace")
    store.geometry("400x500")

    tk.Label(store, text=f"Welcome, {current_user}", font=("Arial", 14, "bold")).pack(pady=10)

    def add_to_cart(product):
        cart.append(product)
        messagebox.showinfo("Cart", f"{product['name']} added.")

    def view_cart():
        cart_win = tk.Toplevel()
        cart_win.title("Your Cart")
        total = sum(p["price"] for p in cart)

        tk.Label(cart_win, text="Items in your cart:", font=("Arial", 12)).pack(pady=5)
        for item in cart:
            tk.Label(cart_win, text=f"{item['name']} - Rs.{item['price']:.2f}").pack()

        tk.Label(cart_win, text=f"Total: Rs.{total:.2f}", font=("Arial", 12, "bold")).pack(pady=10)
        tk.Button(cart_win, text="Checkout", command=lambda:checkout(cart_win)).pack()

    def checkout(win):
        cart.clear()
        win.destroy()
        messagebox.showinfo("Checkout", "Thank you for your purchase!")

    for product in products:
        frame = tk.Frame(store, pady=5)
        frame.pack(fill='x', padx=10)
        tk.Label(frame, text=product["name"], font=("Arial", 12)).pack(side="left")
        tk.Label(frame, text=f"Rs.{product['price']:.2f}", fg="green").pack(side="left", padx=10)
        tk.Button(frame, text="Add", command=lambda p=product: add_to_cart(p)).pack(side="right")

    tk.Button(store, text="View Cart", bg="lightblue", fg="white",command=view_cart).pack(pady=15)
    store.mainloop()

if __name__ == "__main__":
    process()


