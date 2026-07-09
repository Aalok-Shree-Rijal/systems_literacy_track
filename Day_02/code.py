# run this in terminal: pip install requests

import requests

# GET request (getting information)
response = requests.get("https://jsonplaceholder.typicode.com/posts/1")
print("GET Status:", response.status_code)
print("GET Response:", response.json())

# POST request (giving information)
new_post = {
    "title": "API learning",
    "body": "Learning APIs with Python",
    "userId": 1
}

response = requests.post("https://jsonplaceholder.typicode.com/posts/", json=new_post)
print("POST Status:", response.status_code)   # should be 201 (meaning server created something)
print("POST Response:", response.json())

