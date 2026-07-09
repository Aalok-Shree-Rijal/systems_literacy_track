GET is like asking for some data to the api 
POST is like giving a data to the api
(just remember the code syntax bigboy)

for POST you need to create a json file and also state the reason for the POST
format: response = requests.post("{the_url_here}", json={name of the json you created}, headers = {direclty write a json or name of the json you wrote})

##  NOTE    ##
headers are mostly used only when authorization is there.

It seems like in many cases in order to verify if the calling agent has the authority of the
information the necessary things like tokens, passwords, API keys, etc are attached in headers and every 
api has it's own way of identifying it.

for your github token follow these steps:
1. open [Github](https://github.com)
2. login to your id 
3. go to settings
4. go to developer settings
5. go to personal access tokens
6. create a fine-grained token
7. then copy the provided token and paste it in mini_project.py 