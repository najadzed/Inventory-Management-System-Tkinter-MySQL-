import tkinter as tk
from tkinter import messagebox
from products import search_product

def open():
    zed = tk.Toplevel()
    zed.title("Search Product")
    zed.geometry("300x200")

    tk.Label(zed, text="Enter Product Name").pack(pady=5)
    name_entry = tk.Entry(zed)
    name_entry.pack()

    def submit():
        try:
            result = search_product(name_entry.get())
            if result:
                msg = "\n".join([str(r) for r in result])
                messagebox.showinfo("Result", f"Products Found:\n{msg}")
            else:
                messagebox.showinfo("Not Found", "No product found with that name")
        except Exception as e:
            messagebox.showerror("Error", str(e))

    tk.Button(zed, text="SEARCH", command=submit).pack(pady=10)
