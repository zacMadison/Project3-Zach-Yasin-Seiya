class Node:
    _name = "NUL"
    _heuristics = {}
    _connected_edges = []

    def __init__(self, name, heuristics = {}, edges = []):
        self.set_name(name)
        self.set_heuristics(heuristics)
        self.set_connected_edges(edges)



    # Getters for the node's attributes
    def get_name(self):
        return self._name

    def get_heuristics(self):
        return self._heuristics

    def get_connected_edges(self):
        return self._connected_edges


    # Setters for the node's attributes
    def set_name(self, name):
        self._name = name

    def set_heuristics(self, heuristics):
        self._heuristics = heuristics

    def set_connected_edges(self, edges):
        self._connected_edges = edges