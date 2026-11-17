import requests
import json
 


def main():
    test = get_route("Watertown, NY", "Plattsburgh, NY")
    print(test.get("routes"))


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
    API_KEY = "AIzaSyDc18ypE5Y-AI2Yvp3IMtR8cT19P1vKQhg"
    URL = "https://routes.googleapis.com/directions/v2:computeRoutes"
    headers = {
        "Content-Type": "application/json",
        "X-Goog-Api-Key": API_KEY,
        # FieldMask- what info we are requesting back
            # description: returns primary road traveled
        "X-Goog-FieldMask": (
            "routes.duration,routes.distanceMeters,"
            "routes.description,"
            "routes.legs.steps.navigationInstruction"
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