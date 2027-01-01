import json
from pathlib import Path
import requests
from load_fixtures import load_fixtures, get_fixtures, get_opposition
URL = "https://fantasy.premierleague.com/api/bootstrap-static/"
DATA = Path("data.json")
POSITIONS = {1: "Goalkeeper", 2: "Defender", 3: "Midfielder", 4: "Attacker"}

def load_data():
    if DATA.exists():
        return json.loads(DATA.read_text(encoding="utf-8"))
    response = requests.get(URL, timeout=20)
    response.raise_for_status()
    data = response.json()
    DATA.write_text(json.dumps(data), encoding="utf-8")
    return data
def get_player(data, records, opposition):
    
    clubs ={}
    for team in data["teams"]:
        clubs[team["id"]] = team["name"]
    players = []
    for p in data["elements"]:
        if p["element_type"] not in POSITIONS:
            continue 
        player = {
            "id": p["id"],
            "name": p["web_name"],
            "club": clubs[p["team"]],
            "position": POSITIONS[p["element_type"]],
            "price": float(p["now_cost"] / 10),
            "available": p["status"] == "a",
            "total_points": int(p["total_points"]),
            "bonus": int(p["bonus"]),
            "form" : float(p["form"])
        }
        for week in data["events"]:
            if week["is_current"] == True:
                minute = p["minutes"]/(week["id"]*90)
                player["minute_percentage"] = round(minute, 3)
        player["record"] = records[p["team"]]
        player["opposition"] = opposition[p["team"]]
                
            
        position = POSITIONS[p["element_type"]]
        if position != "Goalkeeper":
            player["goals"] = int(p["goals_scored"])
            player["assists"] = int(p["assists"])
        if position in ("Attacker", "Midfielder"):
            player["expected_goals"] = float(p["expected_goals"])
            player["expected_assists"] = float(p["expected_assists"])
            player["penalty_share"] = 1.0 if p["penalties_order"] == 1 else 0.0
        if position in ("Midfielder", "Defender"):
            player["def_contribution_rate"] = float(p["defensive_contribution_per_90"])
        if position != "Attacker":
            player["clean_sheet"] = int(p["clean_sheets"])
        if position == "Goalkeeper":
            player["conceded"] = int(p["goals_conceded"])
            player["saves"] = int(p["saves"])
        players.append(player)
    return players
records = get_fixtures(load_fixtures())
difficulty = get_opposition(load_fixtures())
players  = get_player(load_data(), records, difficulty)
print(len(players))
print(players[0])

    

