import csv
import datetime

# Task Layouts:
# tasks = {
#     "id": "Id",
#     "task": "Item",
#     "date": "Date",
#     "status": "status"
# }

def load_tasks():
    tasks = []

    try:
        with open("task.csv", "r", newline="") as file:
            reader = csv.DictReader(file)

            for row in reader:
                tasks.append(row)

    except FileNotFoundError:
        pass

    return tasks

tasks = load_tasks()

def add_task():
    task_id = len(tasks) + 1
    task = input("Enter Task to track: ")
    dated = datetime.date.today()
    status = "Not Done"

    new_task = {
        "id": task_id,
        "task": task,
        "date": dated,
        "status": status
    }
    tasks.append(new_task)

    with open("task.csv", "a") as content:
        writer = csv.DictWriter(content, fieldnames=["id", "task", "date", "status"])
        if content.tell() == 0:
            writer.writeheader()
        writer.writerow(new_task)
    print("Task added successfully")

def display_tasks():
    for task in tasks:
        print(f"{task['id']} - {task['task']} - {task['date']} - {task['status']}")

def delete_task():
    del_task = input("Enter id to delete a task: ")

    task_found = False

    for task in tasks:
        if task["id"] == del_task:
            tasks.remove(task)
            task_found = True
            print("Task deleted successfully")
            break

    if not task_found:
        print("Task ID not found")
    with open("task.csv", "w", newline="") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=["id", "task", "date", "status"]
        )
        writer.writeheader()
        writer.writerows(tasks)

def update_task():
    task_id_to_update = input("Enter task id: ")
    task_to_update = input("Enter task to update: ")
    for task in tasks:
        if task["task_id"] == task_id_to_update:
            task["task_id"] = task_to_update
            print("Task updated")

def summarize_task():
    task_id = input("Enter task id: ")
    for task in tasks:
        if task["id"] == task_id:
            print(
                f"{task} was added on the {task["dated"]} with the status {task["status"]}"
            )


def track_progress():
    id_to_track = input("Enter an id to mark  status: ")
    for task in tasks:
        if task["status"] == id_to_track:
            task["status"] = "Done"
    

def main():
    menu = input(
        f"=== SELECT AN OPTION FROM THE MENU === \n\n"
        f"1. Add Task\n"
        f"2. Display Tasks\n"
        f"3. Delete Tasks\n"
        f"4. Update Task\n"
        f"5. Summarize Task\n"
        f"6. Track Progress\n"
        f"7. Exit\n\n"
    )

    if menu == "1":
        add_task()
    elif menu == "2":
        display_tasks()
    elif menu == "3":
        delete_task()
    elif menu == "4":
        update_task()
    elif menu == "5":
        summarize_task()
    elif menu == "6":
        track_progress()
    
if __name__ == "__main__":
    main()
