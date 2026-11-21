class Edge:
    _name = "NUL"
    _start_node = None
    _end_node = None
    _distance_time = 0
    _distance = 0
    
    def __init__(self, name = "NUL", start_node = None, end_node = None, distance_time = 0, distance = 0):
        self.set_name(name)
        self.set_start_node(start_node)
        self.set_end_node(end_node)
        self.set_distance_time(distance_time)
        self.set_distance(distance)

    # Getters for the edge's attributes
    def get_name(self):
        return self._name

    def get_start_node(self):
        return self._start_node

    def get_end_node(self):
        return self._end_node

    def get_distance_time(self):
        return self._distance_time

    def get_distance(self):
        return self._distance

    # Setters for the edge's attributes
    def set_name(self, name):
        self._name = name

    def set_start_node(self, start_node):
        self._start_node = start_node

    def set_end_node(self, end_node):
        self._end_node = end_node

    def set_distance_time(self, distance_time):
        self._distance_time = distance_time

    def set_distance(self, distance):
        self._distance = distance
   