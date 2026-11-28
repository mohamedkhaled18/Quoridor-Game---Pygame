from constants import GRID_ROW

class Player:
    def __init__(self, name : str, position, color, allowed_number_of_walls = 10):
        self.name = name
        self.v_walls = set()
        self.h_walls = set()
        self.color = color
        self.initial_position = position
        self.position = position
        self.allowed_number_of_walls = allowed_number_of_walls

    def set_position(self, position):
        self.position = position

    def get_position(self):
        return self.position
        
    def add_wall(self, position, orientation):
        if self.used_number_of_walls() > self.allowed_number_of_walls:
            return
        if orientation not in ['v', 'h']:
            return
        if orientation == 'h':
            self.h_walls.add(position)
        else:
            self.v_walls.add(position)
    
    def used_number_of_walls(self):
        return len(self.v_walls) + len(self.h_walls)