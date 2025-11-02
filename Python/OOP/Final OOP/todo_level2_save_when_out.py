import json
FILE_NAME = "task.json"
def save_tasks(tasks_list):
    with open(FILE_NAME, "w") as f:
        json.dump(tasks_list, f) #josn.dump(ở trang này, sang file khác) ->Chuyển documantary sang file mới

def load_tasks():
    try: 
        with open(FILE_NAME, "r") as f:
            return json.load(f) #json.load(ở trang này, sang file khác) -> load từ file mới về bên đây
    except FileNotFoundError:
        return[]
tasks = load_tasks()
while True:
    print("--- To-Do App ---")
    print("1. View tasks")
    print("2. Add a task")
    print("3. Remove a task")
    print("4. Quit")
    choice = int(input("Enter your choice (1-4): "))
    if choice == 1:
        print("--- Your Tasks ---")
        for view_tasks in tasks:
            print(view_tasks)
    elif choice == 2:
        new_task = input("Enter new task: ")
        tasks.append(new_task) #Để gắn giá trị khách nhập vào danh sách
        save_tasks(tasks)
        print("Task added!")
    elif choice == 3:
        remove_task = input("Enter task to remove: ")
        try :
            tasks.remove(remove_task) #Để xóa trị ra khỏi danh sách/Nhưng nếu danh sách không có giá trị nào vẫn xóa thì sao?
            save_tasks(tasks)
            print("Task removed") 
        except ValueError:
            print("Error: That task is not in the list.")      
    elif choice == 4:
        print("Good bye")
        break
    
    else:
        print("Invalid choice. Please enter a number 1-4.")