import requests

joke_url = 'https://official-joke-api.appspot.com/random_joke'
dad_joke_url = 'https://icanhazdadjoke.com/'

def get_joke(url):
     
    headers = {
        "Accept" : "application/json"
    }
    response = requests.get(url, headers=headers)
    data = response.json()
    return data["joke"]

print(get_joke(dad_joke_url))