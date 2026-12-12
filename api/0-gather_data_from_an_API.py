#!/usr/bin/python3

"""Gather employee TODO list progress from a REST API."""

import requests
import sys

if __name__ == "__main__":
    employee_id = int(sys.argv[1])

    # Retrieve employee information
    user_url = f"https://jsonplaceholder.typicode.com/users/{employee_id}"
    user_response = requests.get(user_url)
    user_data = user_response.json()

    employee_name = user_data.get("name")

    # Retrieve employee TODO tasks
    params= {
        "userId": employee_id
        }
    todos_url = "https://jsonplaceholder.typicode.com/todos"
    todos_response = requests.get(todos_url, params=params)
    todos_data = todos_response.json()

    # Calculate task progress
    total_tasks = len(todos_data)
    completed_tasks = [
        task for task in todos_data if task.get("completed")
    ]

    number_of_done_tasks = len(completed_tasks)

    # Display employee progress
    print(f"Employee {employee_name} is done with tasks({number_of_done_tasks}/{total_tasks}):")

    # Display completed task titles
    for task in completed_tasks:
        print(f"\t {task.get('title')}")
