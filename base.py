# Base class declaring the player identity
class Player:
    def __init__(self, id, name, Position, Price, Club, Available, total_points):
        self.name = name
        self.Position = Position
        self.Price = Price
        self.Club = Club
        self.Available = Available
        self.total_points = total_points 
        self.id = id 

        
