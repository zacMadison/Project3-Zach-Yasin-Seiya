import json
import Node
import Edges

"""
Creates a list of city names that will be used to search JSON and fill out graph
calls other functions to create nodes and edges
Returns: A graph datastructure called "nodes" (was originally just a disctionary of nodes, but is made into a graph by create_edges())
"""
def create_graph():
    cities = [
        "New York City, NY", "Buffalo, NY", "Rochester, NY", "Albany, NY",
        "Syracuse, NY", "Jamestown, NY", "Newburgh, NY", "Plattsburgh, NY",
        "Watertown, NY", "Binghamton, NY", "Massena, NY", "Cortland, NY",
        "Dansville, NY", "Saratoga Springs, NY", "Levittown, NY",
        "Pittsburgh, PA", "Allentown, PA", "Philadelphia, PA", "York, PA",
        "Harrisburg, PA", "Altoona, PA", "State College, PA", "Norristown, PA",
        "Scranton, PA", "Williamsport, PA", "Erie, PA", "Wilkes-Barre, PA",
        "Bedford, PA", "New Castle, PA",
        "Newark, NJ", "Jersey City, NJ", "Trenton, NJ",
        "Cape May, NJ", "Atlantic City, NJ", "Woodbury, NJ",
        "Vineland, NJ", "Newton, NJ", "Milford, NJ", "Phillipsburg, NJ",
        "Lakewood, NJ", "Mays Landing, NJ", "Hackensack, NJ"
    ]   
    # Create nodes for each city and edges between them based on the data in data.json
    nodes = create_nodes(cities)
    create_edges(nodes)

    return nodes

"""
Iterates through the list of cities to create nodes for each city, returns as a dictionary.
Node Class:
    name: The name of the node (city)                                       STR
    connected_edges: The list of edges connected to the node                LIST

Args: 
    cities: A list of city names for which to create nodes
Returns:
    A dictionary of Node objects
"""
def create_nodes(cities):
    nodes = {}
    with open("heuristics.json", "r") as heuristic_file:
        heuristic_data = json.load(heuristic_file)
    for city in cities:
        city_heuristic = heuristic_data.get(city, {})
        nodes[city] = Node.Node(name=city, heuristics=city_heuristic)
    return nodes

"""
Creates edges between nodes based on the data in data.json, which is populated via data from the Google Maps API.
These edges are placed into corresponding node class objects, effectively turning nodes into a graph
Edge Class:
    name: The name of the edge (description from the Google Maps API)       STR
  | location_one: The starting node of the edge                               NODE
  | location_two: The ending node of the edge                                   NODE
  -> These are interchangeable, for our purposes
  | distance_time: The duration of the route                                STR (needs to change if used)
  | distance: The distance of the route in meters                           INT
  -> Either works, so choose whichever seems better. Time is currently in string format, so distance is more convenient.

Args:
    nodes: A dictionary of node object representing cities
Returns:
    Nothing, but does change the passed in nodes dictionary
"""
def create_edges(nodes):
    with open("data.json", "r") as file:
        data = json.load(file)
    # Move the data up one level to access the actual edge data
    data = data[0]
    edges = []

    # Iterate through each edge in the data and create an Edge object, filling from JSON data
    for edge in data:
        edges.append(Edges.Edge(name=edge["routes"][0]["description"],
                                 location_one=nodes[edge["Connecting"][0].strip()],
                                 location_two=nodes[edge["Connecting"][1].strip()],
                                 distance_time=edge["routes"][0]["duration"], distance=edge["routes"][0]["distanceMeters"]))

        # connect the edge to both nodes, making edges accessible from respective nodes.
        node = nodes[edge["Connecting"][0].strip()] 
        node.set_connected_edges(node.get_connected_edges() + [edges[-1]])
        node = nodes[edge["Connecting"][1].strip()]
        node.set_connected_edges(node.get_connected_edges() + [edges[-1]])



