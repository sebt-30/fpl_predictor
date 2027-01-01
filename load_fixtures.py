import json
from pathlib import Path
import requests
URL = "https://fantasy.premierleague.com/api/fixtures/"

FIXTURES = Path ("fixtures.json")


def load_fixtures():
    if FIXTURES.exists():
        return json.loads(FIXTURES.read_text(encoding="utf-8"))
    response = requests.get(URL, timeout=20)
    response.raise_for_status()
    fixtures = response.json()
    FIXTURES.write_text(json.dumps(fixtures), encoding="utf-8")
    return fixtures
def get_fixtures(fixtures):
    points = {}
    played = {}
    for match in fixtures:
        if not match["finished"]:
            continue
        home = match["team_h"]
        away = match["team_a"]
        if match["team_h_score"] > match["team_a_score"]:
            home_points, away_points = 3, 0
        if match["team_h_score"] == match["team_a_score"]:
            home_points, away_points = 1, 1
        if match["team_h_score"] < match["team_a_score"]:
            home_points, away_points = 0, 3

        points[home] = points.get(home, 0) + home_points
        points[away] = points.get(away, 0) + away_points
        played[home] = played.get(home, 0) + 1
        played[away] = played.get(away, 0) + 1
        records = {}
    for club in points:
        records[club] = round(points[club]/(played[club]*3), 3)
    return records
def get_opposition(fixtures):
    upcoming = []
    for match in fixtures:
        if not match["started"] and match["event"] is not None:
            upcoming.append(match)
    opposition = {}
    for match in upcoming:
        home = match["team_h"]
        away = match["team_a"]
        if home not in opposition:
            opposition[home] = match["team_h_difficulty"] / 5 #percentage
        if away not in opposition:
            opposition[away] = match["team_a_difficulty"] / 5
    return opposition


    

record = get_fixtures(load_fixtures())
print(record)
upcoming_difficulty = get_opposition(load_fixtures())
print(upcoming_difficulty)
                      
    



