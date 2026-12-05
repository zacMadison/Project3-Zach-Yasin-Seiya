import math
import json

''' 
This file was a one time script that was written to find the heuristics using the haversine formula and then save it to 
a json file for future use. The heuristic for distance is the first values and is saved in miles and the heuristic for 
time is the second value and is saved in seconds due to the edges data being in seconds. The main function opens the csv
file and adds the cities to a dictionary. Then it iterates the dictionary in O(n^2) to find the heuristics
'''

def main():
  city_cords = {}
  heuristics = {}

  with open("city_coordinates.csv", 'r', encoding="utf-8") as file:
    lines = file.readlines()
    for line in lines[1:]:
      words = line.split(",")
      city = words[0] + "," + words[1]
      lat = float(words[2])
      long = float(words[3])
      city_cords[city] = (lat, long)

  for city1, coord1 in city_cords.items():
    heuristics[city1] = {}
    for city2, coord2 in city_cords.items():
      distance, time = HaversineFormula(coord1[0], coord1[1], coord2[0], coord2[1])
      heuristics[city1][city2] = distance, time

  SaveHeuristics(heuristics)

'''
HaversineFormula
  This function does the math of the haversine formula to calculate the straight line distance from the current city to every other city in the graph.
  First the latitudes and longitudes of the two cities are converted to radians and the difference between them is found since the equation uses 
  trigonometry and radians is easier. Afterwards the calculations to find the angular distance between the two points and then get it in miles.
  Lastly the distance is converted into travel time to have a hueristic for both distance and time.
  
  Args:
    lat1: Latitude coordinates of the first city
    long1: Longitude coordinates of the first city
    lat2: Latitude coordinates of the second city
    long2: Longitude coordinates of the second city
    
  Returns:
    This function returns a tuple with the first float being the distance in miles and the second float being the travel time in seconds
'''
def HaversineFormula(lat1: float, lon1: float, lat2: float, long2: float) -> tuple[float, float]:
  radian_lat1 = math.radians(lat1)
  radian_lon1 = math.radians(lon1)
  radian_lat2 = math.radians(lat2)
  radian_long2 = math.radians(long2)

  diff_lat = radian_lat2 - radian_lat1
  diff_long = radian_long2 - radian_lon1

  a = (math.sin(diff_lat / 2) ** 2 + math.cos(radian_lat1) * math.cos(radian_lat2) * math.sin(diff_long / 2) ** 2)
  c = 2 * math.atan2(math.sqrt(a), math.sqrt(1-a))
  final_distance = round((3959 * c), 2)
  time = round(((final_distance / 70) * 60) * 60, 2)
  return final_distance, time



def SaveHeuristics(heuristics: dict, filename:str="heuristics.json") -> None:
  with open(filename, "w") as file:
    json.dump(heuristics, file, indent=4)
