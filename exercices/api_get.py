import requests

url = "https://jsonplaceholder.typicode.com/todos/5"
reponse = requests.get(url)

print(reponse.status_code)
#donnees = reponse.json()
print(reponse)
print(reponse["title"])
