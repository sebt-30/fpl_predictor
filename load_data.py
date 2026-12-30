import json
from pathlib import Path
import requests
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
def get_player(data):
    clubs ={}
    for team in data["teams"]:
        clubs[team["id"]] = team["name"]
    players = []
    for p in data["elements"]:
        if p["element_type"] not in POSITIONS:
            continue 
        players.append({
            "id": p["id"],
            "name": p["web_name"],
            "club": clubs[p["team"]],
            "position": POSITIONS[p["element_type"]],
            "price": p["now_cost"] / 10,
            "available": p["status"] == "a",
            "total_points": p["total_points"],
        })
    return players

players = get_player(load_data())
print(len(players))
print(players[0])
    
    

