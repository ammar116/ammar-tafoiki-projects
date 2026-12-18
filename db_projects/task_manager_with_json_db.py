import json
import os

def load_db():
    if not os.path.exists("database.json"):
        return {}
    
    with open("database.json", "r") as file:
        return json.load(file)


def save_db(db):
    with open("database.json", "w") as file:
        json.dump(db, file, indent=4)

def add_table(db):
    
    table_name = input("Enter table name:")
    if table_name not in db:
        db[table_name] = []
    else:
        print("Table already exists")

def add_task_to_table(db):
    table_name = input("Enter table name : ")
    if table_name in db:
        task_name = input("enter task name : ")
        try:
            db[table_name].append({"task":task_name, "checked":False})
        except Exception as e:
            print(f'error {e}')
    else:
        print("Table doesn' exist!")


def check_task(db):
    table_name = input("Enter table name : ")
    if table_name in db:
        for index, task in enumerate(db[table_name], start=1): 
            mark = "✔️" if task["checked"] == True else "❌"
            print(f"{index} - {task["task"]} {mark}")
        
        task_index = int(input("Enter task index :")) - 1
        try :
            
            db[table_name][task_index]["checked"] = True
        except Exception as e:
            print(f'error {e}')
    else:
        print("Table doesn' exist!")

def remove_table(db):
    table_name = input("Enter table name : ")
    if table_name in db:
        db.pop(table_name)
    else:
        print("table doesn't exist")

def remove_task(db):
    table = input("Enter table name : ")
    if table in db:
        for index, task in enumerate(db[table], start=1): 
            mark = "✔️" if task["checked"] == True else "❌"
            print(f"{index} - {task["task"]} {mark}")
        task_index = int(input("Enter task number")) - 1
        db[table].pop(task_index)
    else:
        print("table doesn't exist")

def list_tasks(db):
    table_name = input("Enter table name: ")
    if table_name in db:
        for index, task in enumerate(db[table_name], start=1): 
            mark = "✔️" if task["checked"] == True else "❌"
            print(f"{index} - {task["task"]} {mark}")
    else:
        print("table doesn't exist")

def list_tables(db):
    for index, table in enumerate(db, start=1):
        print(f"{index} - {table} {len(db[table])}")



while True:
    db = load_db()

    print("================Welcome to your task manager==================")
    print("""
y 1. Add Table
2. Add Task
3. Check Task
4. Remove Task
5. Remove Table
6. List Tables
7. List Tasks
8. Exit
    """)
    choice = input("Enter your choice : ")
    match choice:
        case "1":
            add_table(db)
        case "2":
            add_task_to_table(db)
        case "3":
            check_task(db)
        case "4":
            remove_task(db)
        case "5":
            remove_table(db)
        case "6":
            list_tables(db)
        case "7":
            list_tasks(db)
        case "8":
            break
    save_db(db)