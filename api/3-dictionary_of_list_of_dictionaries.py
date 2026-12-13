#!/usr/bin/python3
"""Export all employees' TODO tasks to a JSON file."""

import json
import requests

if __name__ == "__main__":
    # Retrieve all employees
    users_url = "https://jsonplaceholder.typicode.com/users"
    users_response = requests.get(users_url)
    users_data = users_response.json()

    # Retrieve all TODO tasks
    todos_url = "https://jsonplaceholder.typicode.com/todos"
    todos_response = requests.get(todos_url)
    todos_data = todos_response.json()

    # Create a dictionary of lists of task dictionaries
    all_employees = {}

    for user in users_data:
        employee_id = str(user.get("id"))
        employee_username = user.get("username")

        all_employees[employee_id] = []

        for todo in todos_data:
            if todo.get("userId") == user.get("id"):
                task = {
                    "username": employee_username,
                    "task": todo.get("title"),
                    "completed": todo.get("completed")
                }

                all_employees[employee_id].append(task)

    # Export all employees' tasks to JSON
    with open("todo_all_employees.json", "w") as file:
        json.dump(all_employees, file)
