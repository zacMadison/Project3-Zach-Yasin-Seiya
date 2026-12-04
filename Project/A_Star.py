import heapq
import math
from itertools import count


METERS_PER_MILE = 1609.344


class A_Star:
    def __init__(self, nodes, heuristics=None):

        self._nodes = nodes
        self._heuristics = heuristics

    def search(self, start, goal):

        start_node = self._nodes[start]
        goal_node = self._nodes[goal]
        if start_node is goal_node:
            return [start], 0

        estimates = self._estimates_in_meters(goal, goal_node)
        order = count()
        queue = [(estimates[start_node], next(order), 0, start_node)]
        distances = {start_node: 0}
        parents = {}
        while queue:
            _, _, distance, node = heapq.heappop(queue)
            if distance != distances[node]:
                continue
            if node is goal_node:
                path = [node.get_name()]
                road = []
                while node in parents:
                    node, edge = parents[node]
                    path.append(node.get_name())
                    road.append(edge.get_name())
                return path[::-1], round(distance / METERS_PER_MILE, 2), road[::-1]

            for edge in node.get_connected_edges():
                neighbor = edge.traverse(node)
                candidate = distance + edge.get_distance()
                if candidate < distances.get(neighbor, math.inf):
                    distances[neighbor] = candidate
                    parents[neighbor] = (node, edge)
                    priority = candidate + estimates[neighbor]
                    heapq.heappush(queue, (priority, next(order), candidate, neighbor))

        return [], None

    def _estimates_in_meters(self, goal, goal_node):
        estimates = {}
        for city, node in self._nodes.items():
            if self._heuristics is None:
                row = node.get_heuristics()
            else:
                row = self._heuristics.get(city, {})
            miles = row.get(goal, 0)
            estimates[node] = (
                miles * METERS_PER_MILE if math.isfinite(miles) and miles >= 0 else 0
            )
        estimates[goal_node] = 0

        consistent = all(
            estimates[node] <= edge.get_distance() + estimates[edge.traverse(node)]
            for node in self._nodes.values()
            for edge in node.get_connected_edges()
        )
        if not consistent:
            estimates = dict.fromkeys(self._nodes.values(), 0)
        return estimates


def a_star(nodes, start, goal, heuristics=None):
    return A_Star(nodes, heuristics).search(start, goal)
