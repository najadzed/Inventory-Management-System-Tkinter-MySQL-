import tkinter as tk
from tkinter import messagebox
from products import delete_product

def open():
    zed = tk.Toplevel()
    zed.title("Delete Product")
    zed.geometry("300x300")
    
    tk.Label(zed, text="Product ID").pack(pady=10)
    dlt_entry = tk.Entry(zed)
    dlt_entry.pack(pady=5)

    def submit():
        try:
            product_id = int(dlt_entry.get())
            delete_product(product_id)
            messagebox.showinfo("Success", "Product Deleted Successfully!")
            zed.destroy()
        except ValueError:
            messagebox.showerror("Error", "Please enter a valid Product ID (number).")
        except Exception as e:
            messagebox.showerror("Error", str(e))

    tk.Button(zed,text="DELETE PRODUCT", command=submit,bg="red",fg="white").pack(pady=15)
