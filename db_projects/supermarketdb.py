import sqlite3
import os
if os.path.exists("supermaket_user_input.py"):
    
    import supermaket_user_input
else:
    with open("supermaket_user_input.py", "w") as f:
        f.write("username = 'admin'")
        f.write("password = 'password'")
conncection = sqlite3.connect("supermaket.db")
cursor = conncection.cursor()
cursor.execute("CREATE TABLE IF NOT EXISTS products(product , quantity)")

def add_product():
    product = input("Enter product name : ")
    product_quantity = int(input("Enter product quantity : "))
    cursor.execute("SELECT quantity FROM products WHERE product = ?", (product,))
    quantity = cursor.fetchone()
    if not quantity:
        try:
            cursor.execute("INSERT INTO products VALUES (?, ?)", (product, product_quantity))
            conncection.commit()
            print("Product added successfully")
        except Exception as ex:
            print("Failed to add product :", ex)
    else:
        try:
            cursor.execute("UPDATE products SET quantity = quantity + ? WHERE product = ?", (product_quantity, product))
            conncection.commit()
        except Exception as ex:
            print("Failed to add product : ", ex)

def remove_product():
    product = input("Enter product name : ")
    try:
        cursor.execute("DELETE FROM products WHERE product = ?", (product,))
        conncection.commit()
        print("Product removed successfully")
    except Exception as ex:
        print("Failed to remove product :", ex)

def sell_product():
    
    try:
        product = input("Enter product name : ")
        product_quantity = int(input("Enter product quantity : "))
        cursor.execute("UPDATE products SET quantity = quantity - ? WHERE product = ?", (product_quantity, product))
        conncection.commit()
        print("Product sold successfully")
    except Exception as ex:
        print("Failed to sell product :", ex)

def list_product():
    try:
        cursor.execute("SELECT * FROM products")
        product_quantity_pairs = cursor.fetchall()
        for index, product in enumerate(product_quantity_pairs, start=1):
            print(f'{index} - {product[0]} : {product[1]} units')
        
    except Exception as ex:
        print("Failed to list products :", ex)

def main():
    while True:
        print('-' * 40)
        print("""
    1 - Add product
    2 - remove product
    3 - sell product
    4 - list products
    5 - exit
        """)
        print("-" * 40)

        choice = input("Enter your choice : ")
        if choice == "1":
            add_product()

        if choice == "2":
            remove_product()
        
        if choice == "3":
            sell_product()
        
        if choice == "4":
            list_product()
        
        elif choice == "5":
            exit()
        else:
            print("Invalid input...")

def launch_manager():
    print("Please enter username and password")
    
    
    
    username = input("Enter username : ")
    password = input("Enter password : ")

    if username == supermaket_user_input.username and password == supermaket_user_input.password:
        print("Welcom to your suprmarket manager ")
        main()
    
    else:
        print("Wrong input! try again!?")
    

if __name__ == "__main__":
    launch_manager()