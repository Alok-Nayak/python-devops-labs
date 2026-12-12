import requests
from datetime import datetime, timezone

ISS_LOCATION = "http://api.open-notify.org/iss-now.json"
ASTRONAUTS = "http://api.open-notify.org/astros.json"

def iss_data(url):
    response = requests.get(url)
    if response.status_code == 200:
        return(response.json())
    else:
        print("Retry...")

def crew_data(url):
    response = requests.get(url)
    if response.status_code == 200:
        return(response.json())
    else:
        print("Retry For Astronuts...")

iss_location = iss_data(ISS_LOCATION)

time = iss_location['timestamp']
latitude = iss_location['iss_position']['latitude']
longitude = iss_location['iss_position']['longitude']

ftime=datetime.fromtimestamp(timestamp=time)

gmap = "https://www.google.com/maps/search/?api=1&query="

print (f"Time: {ftime}")
print (f"latitude:  {latitude} \nlongitude: {longitude}")
print (f"Google Map Link: {gmap}{latitude},{longitude}")

astronauts = crew_data(ASTRONAUTS)

craft = (astronauts["people"][0]["craft"])
name =  (astronauts["people"][0]["name"])

total_crew = len(astronauts["people"])

# iss_crew = []
# tiango_crew = []

# for i in range(total_crew):
#     craft = (astronauts["people"][i]["craft"])
#     if craft == 'ISS':
#         name =  (astronauts["people"][i]["name"])
#         iss_crew.append(name)
#     elif craft == 'Tiangong':
#         name =  (astronauts["people"][i]["name"])
#         tiango_crew.append(name)
#     else:
#         print("No crew memebers found in space!!!")

# print(f"Total ISS Crew: {len(iss_crew)}")
# for i in iss_crew:
#     iss_crew_names = i
#     print(f"ISS Crew Names: {iss_crew_names}")

# print(f"Total Tiango Crew: {len(tiango_crew)}")
# for i in tiango_crew:
#     tiango_crew_names = i
#     print(f"Tiango Crew Names: {tiango_crew_names}")


crew_by_craft = {}

for person in astronauts["people"]:
    craft = person["craft"]
    name = person["name"]

    if craft not in crew_by_craft:
        crew_by_craft[craft] = []

    crew_by_craft[craft].append(name)

for craft, crew_list in crew_by_craft.items():
    print(f"Total {craft} Crew: {len(crew_list)}")
    for member in crew_list:
        print(f"{craft} Crew Name: {member}")