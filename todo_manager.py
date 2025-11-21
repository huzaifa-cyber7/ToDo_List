# Simple in-memory todo store
todo_list = []
counter = 1


def add_task(text):
    global counter
    todo_list.append({
        "id": counter,
        "text": text,
        "done": False
    })
    counter += 1


def delete_task(task_id):
    global todo_list
    todo_list = [t for t in todo_list if t["id"] != task_id]


def update_task(task_id, new_text):
    for t in todo_list:
        if t["id"] == task_id:
            t["text"] = new_text
            break


def toggle_status(task_id):
    for t in todo_list:
        if t["id"] == task_id:
            t["done"] = not t["done"]
            break
