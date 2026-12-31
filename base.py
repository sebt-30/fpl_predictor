
from abc import ABC, abstractmethod
from load_data import load_data, get_player
class Player(ABC): # contracts the derived classes
    def __init__(self, id, name, position, price, club, available, total_points):
        self.name = name
        self.position = position
        self.price = price
        self.club = club
        self.available = available
        self.total_points = total_points 
        self.id = id 

    @abstractmethod 
    def position_features(self):
        pass
    @abstractmethod
    def feature_names(self):
         pass

class Attacker(Player):
    def __init__(self, id, name, position, price, club, available, total_points, goals, 
                 assists, penalty_share, expected_goals, expected_assists, bonus):
        super().__init__(id, name, position, price, club, available, total_points) ## refers to parent
        self.goals = goals 
        self.assists = assists
        self.penalty_share = penalty_share
        self.expected_goals = expected_goals
        self.expected_assists = expected_assists
        self.bonus = bonus 

    def position_features(self):
        return [self.goals, self.assists, self.penalty_share, 
                self.expected_goals, self.expected_assists, self.bonus]
    def feature_names(self):
        return ["goals", "assists", "penalty_share", "expected goals", "expected assists", "bonus"]
class Midfielder(Player):
    def __init__(self, id, name, position, price, club, available, total_points
                 , expected_goals, expected_assists, goals, assists, def_contribution_rate, penalty_share, clean_sheet, bonus):
        super().__init__(id, name, position, price, club, available, total_points)
        self.goals = goals 
        self.assists = assists
        self.penalty_share = penalty_share
        self.expected_goals = expected_goals
        self.expected_assists = expected_assists
        self.def_contribution_rate = def_contribution_rate
        self.clean_sheet = clean_sheet
        self.bonus = bonus
    def position_features(self):
            return [self.goals, self.assists, self.penalty_share, 
                    self.expected_goals, self.expected_assists, 
                    self.def_contribution_rate, self.clean_sheet, self.bonus]
    def feature_names(self):
        return ["goals", "assists", "penalty_share", "expected goals", "expected assists", 
                "def_contribution_rate",  "clean_sheet", "bonus"]
    
class Defender(Player):
    def __init__(self, id, name, position, price, club, available, total_points
                 , goals, assists, def_contribution_rate, clean_sheet, bonus):
        super().__init__(id, name, position, price, club, available, total_points)
        self.goals = goals 
        self.assists = assists
        self.def_contribution_rate = def_contribution_rate
        self.clean_sheet = clean_sheet
        self.bonus = bonus
    def position_features(self):
                return [self.goals, self.assists, 
                        self.def_contribution_rate, self.clean_sheet, self.bonus]
    def feature_names(self):
        return ["goals", "assists", "def_contribution_rate",  "clean_sheet", "bonus"]
    


class Goalkeeper(Player):
    def __init__(self, id, name, position, price, club, available, total_points
                 , conceded, clean_sheet, saves, bonus):
        super().__init__(id, name, position, price, club, available, total_points)
        self.clean_sheet = clean_sheet
        self.bonus = bonus
        self.conceded = conceded
        self.saves = saves
    def position_features(self):
                return [self.conceded, self.clean_sheet, self.saves, self.bonus]
    def feature_names(self):
        return ["conceded", "clean_sheet", "saves", "bonus"]

data = get_player(load_data())     
classes = {"Attacker": Attacker, "Midfielder": Midfielder, "Defender": Defender, "Goalkeeper": Goalkeeper}
players = [] 
for d in data:
    role = classes[d["position"]]
    players.append(role(**d))

print(len(players))
print(players[0].name, players[0].position_features())







