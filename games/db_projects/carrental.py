import sqlite3
import os


if not os.path.exists("carrental_config.py"):
    with open("carrental_config.py", "w") as f:
        f.write("username = 'admin'\n")
        f.write("password = 'password'")
    
else:
    ...

import carrental_config
conection = sqlite3.connect("carrental.db")
cursor = conection.cursor()

cursor.execute("CREATE TABLE IF NOT EXISTS cars(id INTEGER PRIMARY KEY AUTOINCREMENT, brand, model, category, legal_number, color, horsepower, availability)")



def add_car():
    brand = input("Enter car brand : ")
    model = input("Enter model : ")
    category = input("Enter car category : ")
    legal_number = input("Enter car legal number : ")
    color = input("Enter car color : ")
    horsepower = input("Enter car horsepower : ")

    cursor.execute("INSERT INTO cars (brand, model, category, legal_number, color, horsepower, availability) VALUES (?, ?, ?, ?, ?, ?, ?)", (brand, model, category, legal_number, color, horsepower, "available"))
    conection.commit()

    print("car added to the rent list")

def remove_car():
    try:

        car_index = input("Enter car index : ")
        cursor.execute("DELETE FROM cars WHERE id = ?", (car_index,))
        conection.commit()
        print("Car removed from the rental list")
    
    except Exception as ex:
        print("Failed to remove the car from the list : ", ex)

def rent_car():
    try:
        car_index = input("Enter car index : ")
        cursor.execute("UPDATE cars SET availability = ? WHERE id = ?", ("rented", car_index))
        print("car rented successfully")
        conection.commit()
    except Exception as ex:
        print("failed to rend car : ", ex)

def return_car():
    try:
        car_index = input("Enter car index : ")
        cursor.execute("UPDATE cars SET availability = ? WHERE id = ?", ("available", car_index))
        print("car returned successfully")
        conection.commit()
    except Exception as ex:
        print("failed to return car : ", ex)

def show_availabe():
    try:
        cursor.execute("SELECT * FROM cars WHERE availability = ?", ("available",))
        cars = cursor.fetchall()
        if cars:
            for index, car in enumerate(cars, start=1):
                print(f"{index} - {car[1]} {car[2]} ( id n° {car[0]} )")
    except Exception as e:
        print("failed to list availabe cars : ", e)

def show_rented():
    try:
        cursor.execute("SELECT * FROM cars WHERE availability = ?", ("rented",))
        cars = cursor.fetchall()
        if cars:
            for index, car in enumerate(cars, start=1):
                print(f"{index} - {car[1]} {car[2]} ( id n° {car[0]} )")
        else:
            print("No rented cars found.")
    except Exception as e:
        print("failed to list rented cars : ", e)

def list_properties():
    car_index = input("Enter car index : ")
    try:
        cursor.execute("SELECT * FROM cars where id = ?", (car_index,))
        car_properties = cursor.fetchall()
        print("brand : ", car_properties[0][1])
        print("model : ", car_properties[0][2])
        print("category : ", car_properties[0][3])
        print("legal number : ", car_properties[0][4])
        print("color : ", car_properties[0][5])
        print("horsepower : ", car_properties[0][6])
        print("status : ", car_properties[0][7])
    except Exception as e:
        print("failed to retrieve car properties : ", e)

def main_menu():
    while True:
    
        print("="* 10, "Main Menu", "="*10)
        print("""
1. Add a car to rental list
2. Remove Car from list
3. rent car
4. return car
5. show avaiable car
6. show rented cars 
7. list car properties
8. exit
        """)
        
        choice = input("Enter choice : ")
        
        if choice == "1":
            add_car()
        
        elif choice == "2":
            remove_car()
        
        elif choice == "3":
            rent_car()
        
        elif choice == "4":
            return_car()

        elif choice == "5":
            show_availabe()
        
        elif choice == "6":
            show_rented()

        elif choice == "7":
            list_properties()
        
        elif choice == "8":
            exit()

        else:
            print("Invalid input!?")


def launch():
    print("Welcom to your car rental management")
    
    print('-'*40)

    username = input('Enter username (you can configure it in carrental_config.py) : ')
    password = input("Enter password (you can configure it in carrental_config.py) : ")

    if carrental_config.password == password and carrental_config.username == username:
        main_menu()

    else:
        print("Wrong input! try again!?")

if __name__ == "__main__":
    launch()