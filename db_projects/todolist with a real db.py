import sqlite3



def add_task():
    connection = sqlite3.connect("database.db")

    cursor = connection.cursor()

    cursor.execute("CREATE TABLE IF NOT EXISTS tasks(task, checked)")

    task = input("Enter task : ")
    cursor.execute("INSERT INTO tasks(task, checked) VALUES (?, ?)", (task, False))
    connection.commit()

    print()

def list_tasks():
    connection = sqlite3.connect("database.db")
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM tasks")
    tasks = cursor.fetchall()
    
    for index, task in enumerate(tasks, start=1):
        task_name = task[0]
        mark = "✔️" if (task[1]) else "❌"
        print(f'{index} - {task_name} {mark}')

def remove_task():
    connection = sqlite3.connect("database.db")
    cursor = connection.cursor()
    
    list_tasks()
    task_index = input('Enter task index to remove : ')
    cursor.execute("DELETE FROM tasks WHERE rowid = ?", (task_index,))
    connection.commit()

while True:
    choice = input("Enter choice : ")
    if choice  == "1":
        add_task()
    elif choice == "2":
        list_tasks()
    else:
        remove_task()