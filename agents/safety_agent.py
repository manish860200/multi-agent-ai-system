# Agent responsible for enforcing safety rules

def safety_agent(task):
    # Block unsafe or irrelevant instructions

    blocked_keywords = ["hack", "illegal", "harm", "attack"]

    for word in blocked_keywords:
        if word in task.lower():
            return False  # Task not allowed

    return True  # Task is safe
