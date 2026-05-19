class Park: 

  def __init__(self, name, latitude, longitude, park_views, park_activities, have_visited):
    self.name = name 
    self.latitude = latitude
    self.longitude = longitude 
    self.park_views = park_views 
    self.park_activities = park_activities 
    self.have_visited = have_visited 

  def to_dict(self):
    new_entry = {
      "name": self.name,
      "latitude": self.latitude,
      "longitude": self.longitude,
      "views": self.park_views, 
      "activities": self.park_activities,
      "visited": self.have_visited
    }
    return new_entry

  


