import heapq
import math
from itertools import count


METERS_PER_MILE = 1609.344

'''
Class AStar:
    This class implements our A* path finding algorithm.
    
    This algorithm uses a priority queue to determine which nodes to explore following the rules for the A* algorithm. It
    takes in the nodes which is a dictionary of all the cities and a mode which the user can choose between distance or 
    time (defaults to distance). It preforms the search and can expect to receive three variables as output.
'''

class AStar:
    def __init__(self, nodes:dict, mode:str="distance", heuristics:(dict or None)=None) -> None:

        self._nodes = nodes
        self._heuristics = heuristics
        self._mode = mode

    '''
    search(self, start, goal):
        Performs the search using a priority queue to explore nodes based on the A* rules. After finding the lowest cost to
        each node it reconstructs the best path to the destination. The total cost returned defaults to distance unless user
        selects to search by time. The function also finds the roads take to the destination.
        
        Args:
            start(str): The starting node
            goal(str): The destination node
        
        Returns:
            This function returns a tuple containing a list with the path, the total cost represented as a float rounded
            to 2 decimal points, and a list with the roads taken to reach the destination.
        
            tuple (
            path:list: The reconstructed path to the goal node
            cost_rounded:float: The total cost
            road:list: The list of roads taken to get the the goal node
            )
    '''

    def search(self, start:str, goal:str) -> tuple[list, float, list]:

        start_node = self._nodes[start]
        goal_node = self._nodes[goal]
        if start_node is goal_node:
            return [start], 0, []

        estimates = self._estimates(goal, goal_node)
        order = count()
        queue = [(estimates[start_node], next(order), 0, start_node)]
        costs = {start_node: 0}
        parents = {}
        while queue:
            _, _, cost, node = heapq.heappop(queue)
            if cost != costs[node]:
                continue
            if node is goal_node:
                path = [node.get_name()]
                road = []
                while node in parents:
                    node, edge = parents[node]
                    path.append(node.get_name())
                    road.append(edge.get_name())
                if self._mode == "time":
                    cost_rounded = round((cost/60) / 60 , 2)
                else:
                    cost_rounded = round(cost / METERS_PER_MILE, 2)
                return path[::-1], cost_rounded, road[::-1]

            for edge in node.get_connected_edges():
                neighbor = edge.traverse(node)
                edge_cost = self.get_edge_cost(edge)
                candidate = cost + edge_cost
                if candidate < costs.get(neighbor, math.inf):
                    costs[neighbor] = candidate
                    parents[neighbor] = (node, edge)
                    priority = candidate + estimates[neighbor]
                    heapq.heappush(queue, (priority, next(order), candidate, neighbor))

        return [], None, []

    '''
    _estimates(goal:str, goal_node:Node)
        This function gathers the heuristic data from the node objects and determines their heuristic to the goal node. It 
        selects the correct value based on the mode (distance or time), validates it, and returns a dictionary with them. There is a 
        consistency section at the end that was used to confirm all the data matched and could be corrected upon errors. 
        
        Args:
            goal(str): The destination city
            goal_node(Node): Node object of the destination within the graph
            
        Returns:
            A dictionary containing the each city and their heuristic values to the goal node.
    '''

    def _estimates(self, goal:str, goal_node) -> dict :
        estimates = {}
        if self._mode == "time":
            h_index = 1
        else:
            h_index = 0
        for city, node in self._nodes.items():
            if self._heuristics is None:
                row = node.get_heuristics()
            else:
                row = self._heuristics.get(city, {})
            est = row.get(goal, [0, 0])[h_index]
            if not math.isfinite(est) or est < 0:
                est = 0
            if self._mode != "time":
                est *= METERS_PER_MILE
            estimates[node] = est
        estimates[goal_node] = 0

        consistent = all(
            estimates[node] <= self.get_edge_cost(edge) + estimates[edge.traverse(node)]
            for node in self._nodes.values()
            for edge in node.get_connected_edges()
        )
        if not consistent:
            estimates = dict.fromkeys(self._nodes.values(), 0)
        return estimates


    def get_edge_cost(self, edge) -> float or int:
        if self._mode == "time":
            return edge.get_distance_time()
        return edge.get_distance()

'''
a_star(nodes, start, goal, mode, heuristics)
    This function hangs outside of the class to call the A* algorithm from the UI
    
    Args:
        nodes(dict): dictionary of nodes
        start(str): Start city
        goal(str): Destination city
        mode(str): Mode for search either distance or time
        
    Returns:
        tuple: (path:list, cost:float, road:list)
'''

def a_star(nodes:dict, start:str, goal:str, mode:str="distance", heuristics:(dict or None)=None) -> tuple[list, float, list]:
    return AStar(nodes, mode, heuristics).search(start, goal)
