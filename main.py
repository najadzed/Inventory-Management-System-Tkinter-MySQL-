import tkinter as tk
from ui import add_product, delete_product,search_product, update_product, view_products

def main():
    zoro = tk.Tk()
    zoro.title("Inventory Management System")
    zoro.geometry("400x500")
    
    tk.Label(zoro, text="Inventory Management System", font=("Arial", 16),fg="red").pack(pady=20)

    tk.Button(zoro, text="Add Product", width=20, command=add_product.open).pack(pady=5)
    tk.Button(zoro, text="Update Product", width=20, command=update_product.open).pack(pady=5)
    tk.Button(zoro, text="Delete Product", width=20, command=delete_product.open).pack(pady=5)
    tk.Button(zoro, text="View Products", width=20, command=view_products.open).pack(pady=5)
    tk.Button(zoro, text="Search Product", width=20, command=search_product.open).pack(pady=5)

    zoro.mainloop()

if __name__ == "__main__":
    main()

