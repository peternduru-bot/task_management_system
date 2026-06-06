try:
    from task_manager.task_utils import add_task, mark_task_complete, view_pending_tasks, calculate_progress
except (ImportError, ModuleNotFoundError):
    from task_utils import add_task, mark_task_complete, view_pending_tasks, calculate_progress

def main():
    tasks = []
    
    while True:
        print("\n=== Task Management System ===")
        print("1. Add Task")
        print("2. Mark Task as Complete")
        print("3. View Pending Tasks")
        print("4. Check Progress")
        print("5. Exit")
        
        try:
            choice = input("Select an option (1-5): ").strip()
        except EOFError:
            break
        
        if choice == "1":
            try:
                title = input("Enter task title: ")
                add_task(tasks, title)
            except EOFError:
                break
            
        elif choice == "2":
            if len(tasks) == 0:
                print("No working currently.")
            else:
                print("\nAll Tasks:")
                for i, t in enumerate(tasks):
                    status = "✓" if t.get("completed", False) else "✗"
                    print(f"{i + 1}. [{status}] {t['title']}")
                
                try:
                    task_num = int(input("Enter the task number to complete: "))
                    mark_task_complete(tasks, task_num - 1)
                except ValueError:
                    print("Error: Please enter a valid number.")
                except EOFError:
                    break
                    
        elif choice == "3":
            view_pending_tasks(tasks)
            
        elif choice == "4":
            calculate_progress(tasks)
            
        elif choice == "5":
            print("Exiting application. Goodbye!")
            break
        else:
            print("Invalid option. Please choose between 1 and 5.")

if __name__ == "__main__":
    main()