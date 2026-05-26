class Park:
  """Represents a park with its geographic and feature information.
  
  Attributes:
    name (str): The name of the park.
    latitude (float): The latitude coordinate of the park.
    longitude (float): The longitude coordinate of the park.
    park_views (str): Description of notable views in the park.
    park_activities (str): Description of activities available in the park.
    have_visited (str): Whether the user has visited the park ('Yes' or 'No').
  """

  def __init__(self, name, latitude, longitude, park_views, park_activities, have_visited):
    """Initialize a Park instance.
    
    Args:
      name (str): The name of the park.
      latitude (float): The latitude coordinate of the park.
      longitude (float): The longitude coordinate of the park.
      park_views (str): Description of notable views in the park.
      park_activities (str): Description of activities available in the park.
      have_visited (str): Whether the user has visited the park.
    """
    self.name = name 
    self.latitude = latitude
    self.longitude = longitude 
    self.park_views = park_views 
    self.park_activities = park_activities 
    self.have_visited = have_visited 

  def to_dict(self):
    """Convert the Park instance to a dictionary representation.
    
    Returns:
      dict: A dictionary containing the park's information with keys:
        - name: Park name
        - latitude: Park latitude
        - longitude: Park longitude
        - views: Notable views
        - activities: Available activities
        - visited: Visitation status
    """
    new_entry = {
      "name": self.name,
      "latitude": self.latitude,
      "longitude": self.longitude,
      "views": self.park_views, 
      "activities": self.park_activities,
      "visited": self.have_visited
    }
    return new_entry

  


