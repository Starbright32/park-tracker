import json 
import random 
from park import Park 

def get_user_choice():
  """Prompt the user to select an action and return their choice.
  
  Returns:
    str: '1' to add a new park or '2' to get a recommendation.
    
  Raises:
    SystemExit: If the user enters an invalid option.
  """
  print("Welcome to the Park Tracker!")
  user_option = input("What would you like to do? \n1: Add a new park to the Park Tracker\n2: Request a Park Recommendation.\nType either 1 or 2.\n")

  valid_options = {"1", "2"}

  if user_option in valid_options:
      return user_option
  else:
      print("That was not a valid option. Exiting.")
      raise SystemExit(1)

def load_data():
  """Load park data from the parks.json file.
  
  Returns:
    list: A list of dictionaries containing park information.
  """
  with open('parks.json', 'r') as file:
    data = json.load(file)
  return data 

def save_data(data):
  """Save park data to the parks.json file.
  
  Args:
    data (list): A list of dictionaries containing park information.
  """
  with open('parks.json', 'w') as file:
    json.dump(data, file, indent=4)

def create_park():
  """Create a new Park object by prompting the user for park details.
  
  Returns:
    Park: A new Park instance with user-provided information.
  """
  name = input("Enter in the park name:\n")
  latitude = float(input("Enter in the park latitude:\n"))
  longitude = float(input("Enter in the park longitude:\n"))
  park_views = input("Enter in any notable views in the park:\n")
  park_activities = input("Enter in any park activities:\n")
  have_visited = input("Have you visited the park before? Enter Yes or No\n")

  return Park(name, latitude, longitude, park_views, park_activities, have_visited)

def add_park_feature(data):
  """Add a new park to the park tracker.
  
  Creates a new park from user input, converts it to a dictionary,
  adds it to the data list, and saves the updated data to the JSON file.
  
  Args:
    data (list): A list of dictionaries containing park information.
  """
  # Create new park obj
  new_park_obj = create_park()
  # Convert user input to dictionary 
  new_park_dict = new_park_obj.to_dict()
  # Add dictionary to list  
  data.append(new_park_dict)
  # Write dictionary to JSON file 
  save_data(data)
  print("The park was successfully added")

def recommend_park_feature(data):
  """Recommend a park to the user based on their preference.
  
  Prompts the user for their recommendation preference (random or personalized)
  and provides a park recommendation accordingly. Currently implements random
  recommendations.
  
  Args:
    data (list): A list of dictionaries containing park information.
    
  Raises:
    SystemExit: If the user enters an invalid option.
  """
  recommendation_option = input("Would you like a random park suggestion or would you like a personalized recommendation?\nEnter R for Random or P for Personalized.\n")
  
  valid_options = {"P", "R"}
  
  if recommendation_option in valid_options:
    print("A randomized park is requested.")
  else:
    print("That was not a valid option. Exiting.")
    raise SystemExit(1)

  if recommendation_option == "R":
    random_park = random.choice(data)
    print(f"You'll be going to {random_park['name']} today!")

def main():
  """Main entry point for the Park Tracker application.
  
  Loads park data, prompts the user for their desired action,
  and routes to the appropriate feature (add park or get recommendation).
  """
  # 1. Setup / Load Data 
  data = load_data()

  # 2. Get User Choice
  choice = get_user_choice()

  # 3. Route to correct function 
  if choice == "1":
    add_park_feature(data)
  elif choice == "2":
    recommend_park_feature(data)

# Run the program
main()