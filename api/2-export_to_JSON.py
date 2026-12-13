
#!/usr/bin/python3

"""Export employee TODO list progress to JSON."""

import json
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
    params = {"userId": employee_id}
    todos_url = "https://jsonplaceholder.typicode.com/todos"
    todos_response = requests.get(todos_url, params=params)
    todos_data = todos_response.json()

    # Create the JSON data structure
    tasks = []

    for todo in todos_data:
        tasks.append({
            "task": todo.get("title"),
            "completed": todo.get("completed"),
            "username": employee_username
        })

    data = {
        str(employee_id): tasks
    }

    # Export the data into a JSON file
    with open(f"{employee_id}.json", "w") as file:
        json.dump(data, file)
