class Edge:
    _name = "NUL"
    _location_one = None
    _location_two = None
    _distance_time = 0
    _distance = 0
    
    def __init__(self, name = "NUL", location_one = None, location_two = None, distance_time = 0, distance = 0):
        self.set_name(name)
        self.set_location_one(location_one)
        self.set_location_two(location_two)
        self.set_distance_time(distance_time)
        self.set_distance(distance)


    # Helper for traversal
    def traverse(self, orgin):
        if orgin == self._location_one:
            return self._location_two
        elif orgin == self._location_two:
            return self._location_one
        return None


    # Getters for the edge's attributes
    def get_name(self):
        return self._name

    def get_location_one(self):
        return self._location_one

    def get_location_two(self):
        return self._location_two

    def get_distance_time(self):
        return float(self._distance_time.removesuffix("s"))

    def get_distance(self):
        return float(self._distance)

    # Setters for the edge's attributes
    def set_name(self, name):
        self._name = name

    def set_location_one(self, location_one):
        self._location_one = location_one

    def set_location_two(self, location_two):
        self._location_two = location_two

    def set_distance_time(self, distance_time):
        self._distance_time = distance_time

    def set_distance(self, distance):
        self._distance = distance
   