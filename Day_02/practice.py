import requests

url = "https://jsonplaceholder.typicode.com/posts/3"
response = requests.get(url)

# this gets the status code
print(response.status_code)

# this only prints the title of the json response
print(response.json()["title"])

my_post = {
    "name" : "Aalok",
    "message" : "keep on doing what you are doing"
}

response = requests.post("https://jsonplaceholder.typicode.com/posts", json=my_post)

print(response.status_code)
print(response.json())

