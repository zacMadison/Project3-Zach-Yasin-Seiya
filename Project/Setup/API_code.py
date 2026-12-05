import requests
import json
 

"""
Programmed by Zach M.
Main()
    Interfaces with google API in order to obtain distance and time for traveling between each location
    Creates a json, if not present, otherwise appends to data.json
    To Use:
        input [City], [State Abbreviation] twice to find connecting road and distance, press q when prompted to exit the program,
            A call is made to get_route with the information provided
            at this point the json file is created using the input cities
    Args: None, but requires input from the terminal, and searches for an existing json in the same directory
    Ret: None, bet generates a json file
"""
def main():
    running = True
    with open("data.json", "r", encoding="utf-8") as file:
        data = json.load(file)
    data = [data]
    while running:
        print("Enter First Location:")
        location1 = input()
        print("Enter Second Location")
        location2 = input()
        route = get_route(location1, location2)
        route["Connecting"] = [location1, location2]

        data.append(route)
        print("To continue, press Enter. To quit, type q then hit Enter")
        
        if input() == "q":
            running = False
            with open("data.json", "w") as file:
                json.dump(data, file, indent=4)
            
                
        


"""
    Actual API implementation
        Interacts with Googlemaps API to get the route between two cities/location via driving
    
    Returns: Dictionary with inforamtion wrapped in json
    Args: 
        orgin- Departure point 
        destination- Selfdescriptive (note: for our purposes origin and dest are irrelevant)
            FORMAT: City, State Abbreviation (IE: Kearney, NE)
"""
def get_route(origin: str, destination: str) -> dict:
    API_KEY = "nu-uh"
    URL = "https://routes.googleapis.com/directions/v2:computeRoutes"
    headers = {
        "Content-Type": "application/json",
        "X-Goog-Api-Key": API_KEY,
        # FieldMask- what info we are requesting back
            # description: returns primary road traveled
        "X-Goog-FieldMask": (
            "routes.duration,routes.distanceMeters,"
            "routes.description"
        ),
    }
    body = {
        "origin": {"address": origin},
        "destination": {"address": destination},
        "travelMode": "DRIVE"
    }
 
    response = requests.post(URL, headers=headers, json=body, timeout=15)
    response.raise_for_status()
    return response.json()
 


if __name__ == "__main__":
    main()