import requests

API_KEY = 'OA8A8A9IG98UMI06'
url='https://www.alphavantage.co/'
symbol=input("Enter the symbol (e.g., 'AMZN', 'IBM', 'GOOGL') of company you want for stockmarket: ")

query=f'query?function=TIME_SERIES_DAILY&symbol={symbol}&apikey={API_KEY}'
api_url = url + query

def get_data(url):
    response = requests.get(url)
    if response.status_code == 200:
        print("Data retrieved successfully")
        return response.json()
    else:
        print("Failed to retrieve data")
        return None

# print(get_data(api_url))

for key, value in get_data(api_url).items():
    if key == 'Time Series (Daily)':
        continue
    else:
        print(f"{key}: {value}") 
        print("--------------------------------------------------")
