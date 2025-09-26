import tkinter as tk
from tkinter import messagebox
from products import update_product

def open():
    zed = tk.Toplevel()
    zed.title("Update Product")
    zed.geometry("300x300")
    tk.Label(zed,text="Product ID").pack()
    product_entry=tk.Entry(zed)
    product_entry.pack()
    tk.Label(zed,text="New Quantity:").pack()
    qnty_entry=tk.Entry(zed)
    qnty_entry.pack()
    tk.Label(zed,text="New Price:").pack()
    price_entry=tk.Entry(zed)
    price_entry.pack()
    tk.Label(zed,text="New Supplier:").pack()
    spl_entry=tk.Entry(zed)
    spl_entry.pack()
    
    def submit():
        try:
            product_id = int(product_entry.get())
            quantity = qnty_entry.get() or None
            price = price_entry.get() or None
            supplier = spl_entry.get() or None

            update_product(product_id, quantity, price, supplier)

            messagebox.showinfo("Success", "Product updated successfully!")
            zed.destroy()
        except Exception as e:
            messagebox.showerror("Error", str(e))

    tk.Button(zed, text="UPDATE PRODUCT", command=submit,bg="blue").pack(pady=10)