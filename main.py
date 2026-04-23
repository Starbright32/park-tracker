import json 

with open('parks.json', 'r') as file: 
  data = json.load(file)

print(data)