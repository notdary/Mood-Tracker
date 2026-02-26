import json
from datetime import datetime

date = datetime.now().strftime("%Y-%m-%d")
mood = input("How are you feeling today? (1-10) ")
note = input("Any thoughts? ")

entry = {
    "date": date,
    "mood": mood,
    "note": note
}

try:
    with open("moodtracker.json", "r") as file:
        data = json.load(file)
except FileNotFoundError:
    data = []

data.append(entry)

with open("moodtracker.json", "w") as file:
    json.dump(data, file, indent=4)
    
print("Your mood has been logged.🫶🏻⭐")

user_input = input("Would you like to see your mood history? (yes/no) ").lower()
if user_input == "yes":
    user_input_date = input("Enter a date (YYYY-MM-DD) to see your mood for that day: ")
    for entry in data:
        if entry["date"] == user_input_date:
            print(f"On {entry['date']} you felt {entry['mood']} and noted: {entry['note']}")
        else:
            print(f"No entry found for {user_input_date}. We are sorry.")

else:
    print("Okay, have a great day! 🌟")
        