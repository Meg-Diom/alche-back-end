
#!/usr/bin/python3
"""Gather employee TODO list progress from a REST API."""

import requests
import sys


if __name__ == "__main__":
    employee_id = int(sys.argv[1])

    user_url = "https://jsonplaceholder.typicode.com/users/{}".format(
        employee_id
    )
    user_response = requests.get(user_url)
    user_data = user_response.json()

    employee_name = user_data.get("name")

    todos_url = "https://jsonplaceholder.typicode.com/todos"
    todos_response = requests.get(
        todos_url, params={"userId": employee_id}
    )
    todos_data = todos_response.json()

    total_tasks = len(todos_data)
    completed_tasks = [
        task for task in todos_data if task.get("completed")
    ]

    number_of_done_tasks = len(completed_tasks)

    print("Employee {} is done with tasks({}/{}):".format(
        employee_name, number_of_done_tasks, total_tasks
    ))

    for task in completed_tasks:
        print("\t {}".format(task.get("title")))

