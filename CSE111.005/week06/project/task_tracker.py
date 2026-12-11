# FINAL PROJECT
# CLI TASK TRACKER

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

def save_tasks():
    with open("task.csv", "w", newline="") as file:
        fieldnames = ["id", "task", "date", "status"]

        writer = csv.DictWriter(file, fieldnames=fieldnames)

        writer.writeheader()
        writer.writerows(tasks)

def add_task():
    if tasks:
        task_id = max(int(task["id"]) for task in tasks) + 1
    else:
        task_id = 1

    task_name = input("Enter Task to track: ")
    dated = datetime.date.today()

    new_task = {
        "id": str(task_id),
        "task": task_name,
        "date": str(dated),
        "status": "Not Done"
    }

    tasks.append(new_task)
    save_tasks()

    print("Task added successfully!")


def display_tasks():
    if not tasks:
        print("No tasks available.")
        return

    for task in tasks:
        print(
            f"{task['id']} - {task['task']} - "
            f"{task['date']} - {task['status']}"
        )


def delete_task():
    del_task = input("Enter ID to delete a task: ")

    for task in tasks:
        if task["id"] == del_task:
            tasks.remove(task)
            save_tasks()

            print("Task deleted successfully!")
            return

    print("Task ID not found.")

def update_task():
    task_id = input("Enter task ID: ")

    for task in tasks:
        if task["id"] == task_id:
            new_task = input("Enter the new task: ")

            task["task"] = new_task

            save_tasks()

            print("Task updated successfully!")
            return

    print("Task ID not found.")

def summarize_task():
    task_id = input("Enter task ID: ")

    for task in tasks:
        if task["id"] == task_id:
            print(
                f"{task['task']} was added on "
                f"{task['date']} with the status "
                f"{task['status']}."
            )
            return

    print("Task ID not found.")


def track_progress():
    task_id = input("Enter task ID to mark as done: ")

    for task in tasks:
        if task["id"] == task_id:
            task["status"] = "Done"

            save_tasks()

            print("Task marked as Done!")
            return

    print("Task ID not found.")
    

def main():
    while True:
        menu = input(
            "\n=== SELECT AN OPTION FROM THE MENU ===\n\n"
            "1. Add Task\n"
            "2. Display Tasks\n"
            "3. Delete Task\n"
            "4. Update Task\n"
            "5. Summarize Task\n"
            "6. Track Progress\n"
            "7. Exit\n\n"
            "Enter your choice: "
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

        elif menu == "7":
            print("Thank you for using Task Tracker!")
            break

        else:
            print("Invalid option. Please try again.")


    
if __name__ == "__main__":
    main()
