import tkinter as tk
from products import add_product
from tkinter import messagebox

def open():
    zed=tk.Toplevel()
    zed.title("Add Product")
    zed.geometry("300x300")

    tk.Label(zed,text="Name").pack()
    name_entry= tk.Entry(zed)
    name_entry.pack()
    tk.Label(zed,text="Quantity").pack()
    qnty_entry=tk.Entry(zed)
    qnty_entry.pack()
    tk.Label(zed,text="Price").pack()
    price_entry=tk.Entry(zed)
    price_entry.pack()
    tk.Label(zed,text="Supplier").pack()
    spl_entry=tk.Entry(zed)
    spl_entry.pack()
    def submit():
        try:
            add_product(name_entry.get(),int(qnty_entry.get()),float(price_entry.get()),spl_entry.get())
            messagebox.showinfo("Success","Product Successfully Added")
            zed.destroy()
        except Exception as e:
            messagebox.showinfo("Error",e)
    tk.Button(zed,text="ADD PRODUCT",command=submit,bg="green",fg="white").pack(pady=10)
    