#!/usr/bin/python3

"""Export employee TODO list progress to CSV."""

import csv
import requests
import sys

if __name__ == "__main__":
    employee_id = int(sys.argv[1])

    # Retrieve employee information

    user_url = f"https://jsonplaceholder.typicode.com/users/{employee_id}"
    user_response = requests.get(user_url)
    user_data = user_response.json()

    employee_username = user_data.get("username")

    # Retrieve all employee TODO tasks

    params = {
        "userId": employee_id
        }
    todos_url = "https://jsonplaceholder.typicode.com/todos"
    todos_response = requests.get(todos_url, params=params)
    todos_data = todos_response.json()

    # Create the CSV file

    with open("{}.csv".format(employee_id), "w", newline="") as file:
        writer = csv.writer(file, quoting=csv.QUOTE_ALL)

        for todo in todos_data:
            todo_status = todo.get("completed")
            todo_title = todo.get("title")

            writer.writerow([
                employee_id,
                employee_username,
                todo_status,
                todo_title
            ])

