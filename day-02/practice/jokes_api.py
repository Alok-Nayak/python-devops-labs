import requests

joke_url = 'https://official-joke-api.appspot.com/random_joke'
dad_joke_url = 'https://icanhazdadjoke.com/'

def get_joke(url):
    headers = {
        "Accept" : "application/json"
    }
    try:
        response = requests.get(url, headers=headers)
        if response.status_code == 200:
            return response.json()
        else:
            print("No Response From API !!!")
            return None 
    except requests.exceptions.RequestException:
        print("Network error! Check your internet connection.")
        return None

mood = input("Which joke would you like to hear? e.g.(dad, pj): ").lower()

if mood == 'dad':
    url = dad_joke_url
    final_joke = get_joke(url)
    if final_joke:
        print(final_joke["joke"])
else:
    url = joke_url
    final_joke = get_joke(url)
    if final_joke:
        # Added a clean line break between setup and punchline
        print(f"{final_joke['setup']}\n{final_joke['punchline']}") 