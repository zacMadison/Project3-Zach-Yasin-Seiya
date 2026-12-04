import heapq
import math
from itertools import count


METERS_PER_MILE = 1609.344


class A_Star:
    def __init__(self, nodes, mode="distance", heuristics=None):

        self._nodes = nodes
        self._heuristics = heuristics
        self._mode = mode

    def search(self, start, goal):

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
                    rounded = round((cost/60) / 60 , 2)
                else:
                    rounded = round(cost / METERS_PER_MILE, 2)
                return path[::-1], rounded, road[::-1]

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

    def _estimates(self, goal, goal_node):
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

    def get_edge_cost(self, edge):
        if self._mode == "time":
            return edge.get_distance_time()
        return edge.get_distance()


def a_star(nodes, start, goal, mode="distance",  heuristics=None):
    return A_Star(nodes, mode, heuristics).search(start, goal)
