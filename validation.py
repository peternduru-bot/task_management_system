def validate_task_title(title):
    """
    Validates that the task title is not empty or just whitespace.
    Raises a ValueError if title is completely invalid or None.
    """
    if title is None:
        raise ValueError("Title cannot be None")
        
    # Check for if len() after stripping whitespace
    if len(str(title).strip()) == 0:
        raise ValueError("Task title cannot be empty.")
        
    return True