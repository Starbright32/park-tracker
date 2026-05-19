import json 
from park import Park 

# Welcome Message 
print("Welcome to the Park Tracker!")
userOption = input("What would you like to do? \n1: Add a new park to the Park Tracker\n2: Request a Park Recommendation.\nType either 1 or 2.\n")

validOptions = {"1", "2"}

if userOption in validOptions:
    print(f"Option {userOption} selected.")
else:
    print("That was not a valid option. Exiting.")
    raise SystemExit(1)

# Collect input 
def create_park():
  name = input("Enter in the park name:\n")
  latitude = float(input("Enter in the park latitude:\n"))
  longitude = float(input("Enter in the park longitude:\n"))
  park_views = input("Enter in any notable views in the park:\n")
  park_activities = input("Enter in any park activities:\n")
  have_visited = input("Have you visited the park before? Enter Yes or No\n")

  return Park(name, latitude, longitude, park_views, park_activities, have_visited)

if userOption == "1":
  # Load the data 
  with open('parks.json', 'r') as file:
    data = json.load(file)
  # Create new park obj
  new_park_obj = create_park()
  # Convert user input to dictionary 
  new_park_dict = new_park_obj.to_dict()
  # Add dictionary to list  
  data.append(new_park_dict)
  # Write dictionary to JSON file 
  with open('parks.json', 'w') as file:
    json.dump(data, file, indent=4)
  print("The park was successfully added")
  


