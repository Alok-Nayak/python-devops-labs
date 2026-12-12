import requests

url = "https://zenquotes.io/api/random"


def quote_function(url):

    headers = {
    "Accept": "application/json"
}
    try:
        response = requests.get(url=url, headers=headers)
        if response.status_code == 200:
            return response
        else:
            print("No Response From API !!!")
            return None
    except requests.exceptions.RequestException:
        print("Network error! Check your internet connection.")
        return None

quote_data = quote_function(url).json()

quote =   (quote_data[0]['q'])
author = (quote_data[0]['a'])

print(f'"{quote}" — {author}')