info = {
    "name": "Alok Nayak",
    "age": 29,
    "city": "Tokyo",
    "married": True,
    "hobbies": ["reading", "traveling", "coding"]
}

print(f"My name is {info['name']}")
print(f"I am {info['age']} years old")
print(f"I live in {info['city']}")
print(f"My favorite food is {info.get('favorite_food', 'Not specified')}")
print(f"Marital status: {'Married' if info['married'] else 'Single'}")
print("My hobbies are:")
for hobby in info['hobbies']:
    print(f" - {hobby}")

info.update({"favorite_food": "Sushi"})
print(f"My favorite food is {info.get('favorite_food', 'Not specified')}")

for key in info:
    print(key)

    
#Iterate a dictionary using items() method
for key, value in info.items():
    print(f"{key}: {value}")