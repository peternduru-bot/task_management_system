try:
    from task_manager.validation import validate_task_title
except (ImportError, ModuleNotFoundError):
    from validation import validate_task_title

def add_task(task_list, title):
    """
    Validates the title and adds a new task dictionary to the task list.
    """
    try:
        if validate_task_title(title):
            new_task = {
                "title": title.strip(),
                "completed": False
            }
            task_list.append(new_task)
            print("Task added successfully!")
            return True
    except ValueError:
        print("Error: Task title cannot be empty.")
        return False

def mark_task_complete(task_list, index):
    """
    Marks a task as complete using its index.
    """
    try:
        if 0 <= index < len(task_list):
            task_list[index]["completed"] = True
            print("Task marked as complete!")
            return True
        else:
            print("Error: Invalid task number.")
            return False
    except (TypeError, ValueError):
        print("Error: Please enter a valid number.")
        return False

def view_pending_tasks(task_list):
    """
    Displays all tasks that are currently not completed.
    """
    pending_tasks = [task for task in task_list if not task["completed"]]
    
    if len(pending_tasks) == 0:
        print("No pending tasks currently.")
    else:
        print("\n--- Pending Tasks ---")
        for idx, task in enumerate(task_list):
            if not task["completed"]:
                print(f"{idx + 1}. {task['title']}")

def calculate_progress(task_list):
    """
    Calculates the percentage of completed tasks.
    Returns a float percentage or prints a message if empty.
    """
    if not task_list or len(task_list) == 0:
        print("No working currently.")
        return 0.0
        
    completed_count = sum(1 for task in task_list if task.get("completed", False))
    percentage = (completed_count / len(task_list)) * 100.0
    print(percentage)
    return percentage