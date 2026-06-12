tasks = []

def get_weather(city: str):
    return f"Current weather lookup for {city}"

def calculate(expression: str):
    try:
        return str(eval(expression))
    except:
        return "Invalid expression"

def create_task(task: str):
    tasks.append(task)
    return f"Task created: {task}"

def get_tasks():
    if not tasks:
        return "No tasks found"

    return "\n".join([f"{i + 1}. {task}" for i, task in enumerate(tasks)])
