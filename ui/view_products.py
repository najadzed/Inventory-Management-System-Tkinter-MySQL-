import tkinter as tk
from tkinter import ttk, messagebox
from products import view_product 

def open():
    zed = tk.Toplevel()
    zed.title("View Products")
    zed.geometry("600x400")

    tk.Label(zed, text="All Products", font=("Arial", 16)).pack(pady=10)

    tree = ttk.Treeview(
        zed,
        columns=("id", "name", "quantity", "price", "supplier"),
        show="headings"
    )
    tree.heading("id", text="ID")
    tree.heading("name", text="Name")
    tree.heading("quantity", text="Quantity")
    tree.heading("price", text="Price")
    tree.heading("supplier", text="Supplier")

    tree.pack(fill="both", expand=True, padx=10, pady=10)

    try:
        products = view_product() 
        for prod in products:
            tree.insert("", "end", values=prod)
    except Exception as e:
        messagebox.showerror("Error", str(e))

    zed.mainloop()
