tasks = []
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
        tasks.append(new_task)
        print("Task added!")
    elif choice == 3:
        remove_task = input("Enter task to remove: ")
        try :
            tasks.remove(remove_task)
            print("Task removed") 
        except ValueError:
            print("Error: That task is not in the list.")      
    elif choice == 4:
        print("Good bye")
        break
    
    else:
        print("Invalid choice. Please enter a number 1-4.")