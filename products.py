from db import get_connection

def add_product(name,quantity,price,supplier):
    conn = get_connection()
    cursor = conn.cursor()
    query = "INSERT INTO products(name,quantity,price,supplier) VALUES (%s,%s,%s,%s)"
    values = (name,quantity,price,supplier)
    cursor.execute(query,values)
    conn.commit()
    conn.close()
def view_product():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM products;")
    rows = cursor.fetchall()
    return rows
def update_product(product_id,quantity=None,price=None,supplier=None):
    conn = get_connection()
    cursor = conn.cursor()
    if quantity is not None:
        cursor.execute("UPDATE products SET quantity=%s where product_id=%s",(quantity,product_id))
    elif price is not None:
        cursor.execute("UPDATE products SET price=%s where product_id=%s",(price,product_id))
    elif supplier is not None:
        cursor.execute("UPDATE products SET supplier=%s where product_id=%s",(supplier,product_id))
    conn.commit()
    conn.close()
def delete_product(product_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM products WHERE product_id=%s",(product_id,))
    conn.commit()
    conn.close()
def search_product(name):
    conn = get_connection()
    cursor = conn.cursor()
    query = "SELECT * FROM products where name like %s"
    cursor.execute(query)
    conn.commit()
    conn.close()
def search_product(name):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT * FROM products WHERE name LIKE %s", (f"%{name}%",))
    result = cur.fetchall()
    conn.close()
    return result