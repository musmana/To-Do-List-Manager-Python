# Initialize an empty to-do list with task status
todo_list = []

# Function to add a task
def add_task(task):
    todo_list.append({"task": task, "completed": False})
    print(f"Task '{task}' added!")

# Function to remove a task
def remove_task(task_index):
    if 0 <= task_index < len(todo_list):
        removed_task = todo_list.pop(task_index)
        print(f"Task '{removed_task['task']}' removed!")
    else:
        print("Invalid task number!")

# Function to mark task as completed
def complete_task(task_index):
    if 0 <= task_index < len(todo_list):
        todo_list[task_index]["completed"] = True
        print(f"Task '{todo_list[task_index]['task']}' marked as completed!")
    else:
        print("Invalid task number!")

# Function to mark task as pending
def pending_task(task_index):
    if 0 <= task_index < len(todo_list):
        todo_list[task_index]["completed"] = False
        print(f"Task '{todo_list[task_index]['task']}' marked as pending!")
    else:
        print("Invalid task number!")

# Function to display all tasks
def display_tasks():
    if not todo_list:
        print("\nNo tasks to show!")
    else:
        print("\nTo-Do List:")
        print("-" * 50)
        for index, task_item in enumerate(todo_list, start=1):
            status = "✓" if task_item["completed"] else "○"
            print(f"{index}. [{status}] {task_item['task']}")
        print("-" * 50)

# Function to display pending tasks only
def display_pending_tasks():
    pending_tasks = [task for task in todo_list if not task["completed"]]
    if not pending_tasks:
        print("\nNo pending tasks! All tasks are completed!")
    else:
        print("\nPending Tasks:")
        print("-" * 40)
        for index, task_item in enumerate(pending_tasks, start=1):
            print(f"{index}. {task_item['task']}")
        print("-" * 40)

# Function to display completed tasks only
def display_completed_tasks():
    completed_tasks = [task for task in todo_list if task["completed"]]
    if not completed_tasks:
        print("\nNo completed tasks yet!")
    else:
        print("\nCompleted Tasks:")
        print("-" * 40)
        for index, task_item in enumerate(completed_tasks, start=1):
            print(f"{index}. ✓ {task_item['task']}")
        print("-" * 40)

# Function to clear all tasks
def clear_all_tasks():
    global todo_list
    if todo_list:
        confirmation = input("Are you sure you want to clear all tasks? (y/n): ").lower()
        if confirmation == 'y':
            todo_list.clear()
            print("All tasks cleared!")
        else:
            print("Operation cancelled.")
    else:
        print("No tasks to clear!")

# Function to get task statistics
def show_statistics():
    total_tasks = len(todo_list)
    completed_tasks = len([task for task in todo_list if task["completed"]])
    pending_tasks = total_tasks - completed_tasks
    
    print("\nTask Statistics:")
    print("-" * 30)
    print(f"Total tasks: {total_tasks}")
    print(f"Completed: {completed_tasks}")
    print(f"Pending: {pending_tasks}")
    
    if total_tasks > 0:
        completion_rate = (completed_tasks / total_tasks) * 100
        print(f"Completion rate: {completion_rate:.1f}%")
    print("-" * 30)

# Function to edit a task
def edit_task(task_index, new_task):
    if 0 <= task_index < len(todo_list):
        old_task = todo_list[task_index]["task"]
        todo_list[task_index]["task"] = new_task
        print(f"Task '{old_task}' updated to '{new_task}'!")
    else:
        print("Invalid task number!")

# Menu-driven program
def main():
    print("=" * 50)
    print("        TO-DO LIST MANAGER")
    print("=" * 50)
    
    while True:
        print("\nMenu Options:")
        print("1. Add Task")
        print("2. Remove Task")
        print("3. Mark Task as Completed")
        print("4. Mark Task as Pending")
        print("5. View All Tasks")
        print("6. View Pending Tasks")
        print("7. View Completed Tasks")
        print("8. Edit Task")
        print("9. Show Statistics")
        print("10. Clear All Tasks")
        print("11. Exit")
        
        try:
            choice = int(input("\nEnter your choice (1-11): "))
            
            if choice == 1:
                task = input("Enter task: ").strip()
                if task:
                    add_task(task)
                else:
                    print("Error: Task cannot be empty!")
                    
            elif choice == 2:
                display_tasks()
                if todo_list:
                    try:
                        task_num = int(input("Enter task number to remove: ")) - 1
                        remove_task(task_num)
                    except ValueError:
                        print("Please enter a valid number!")
                        
            elif choice == 3:
                display_pending_tasks()
                if any(not task["completed"] for task in todo_list):
                    try:
                        task_num = int(input("Enter task number to mark as completed: ")) - 1
                        complete_task(task_num)
                    except ValueError:
                        print("Please enter a valid number!")
                        
            elif choice == 4:
                display_completed_tasks()
                if any(task["completed"] for task in todo_list):
                    try:
                        task_num = int(input("Enter task number to mark as pending: ")) - 1
                        pending_task(task_num)
                    except ValueError:
                        print("Please enter a valid number!")
                        
            elif choice == 5:
                display_tasks()
                
            elif choice == 6:
                display_pending_tasks()
                
            elif choice == 7:
                display_completed_tasks()
                
            elif choice == 8:
                display_tasks()
                if todo_list:
                    try:
                        task_num = int(input("Enter task number to edit: ")) - 1
                        new_task = input("Enter new task description: ").strip()
                        if new_task:
                            edit_task(task_num, new_task)
                        else:
                            print("Error: Task cannot be empty!")
                    except ValueError:
                        print("Please enter a valid number!")
                        
            elif choice == 9:
                show_statistics()
                
            elif choice == 10:
                clear_all_tasks()
                
            elif choice == 11:
                print("Thank you for using To-Do List Manager!")
                print("Goodbye!")
                break
                
            else:
                print("Invalid choice! Please enter a number between 1-11.")
                
        except ValueError:
            print("Invalid input! Please enter a valid number.")
        except KeyboardInterrupt:
            print("\n\nProgram interrupted by user. Exiting...")
            break

# Run the program
if __name__ == "__main__":
    main()