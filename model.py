import numpy as np
from base import players    
Attackers = []
Midfielders = []
Defenders = []
Goalkeepers = []
for p in players:
    if p.position == "Attacker":
        Attackers.append(p)
a_features = np.array([p.position_features() for p in Attackers])

for p in players:
    if p.position == "Midfielder":
        Midfielders.append(p)
m_features = np.array([p.position_features() for p in Midfielders])

for p in players:
    if p.position == "Defender":
        Defenders.append(p)
d_features = np.array([p.position_features() for p in Defenders])

for p in players:
    if p.position == "Goalkeeper":
        Goalkeepers.append(p)
g_features = np.array([p.position_features() for p in Goalkeepers])


def scale(features):
    mean = features.mean(axis=0)
    std = features.std(axis=0)
    std[std == 0] = 1
    return (features - mean)/std

a_scaled = scale(a_features)
m_scaled = scale(m_features)
d_scaled = scale(d_features)
g_scaled = scale(g_features)


a_weights = np.array([
    1.0,    # goals (4 pts)
    0.75,   # assists (3 pts)
    1.5,    # penalty_share
    2.0,    # expected goals
    1.5,    # expected assists
    0.5,    # bonus
    2.0,    # form
    2.0,    # minute_percentage
    0.5,    # record
   -1.0,    # opposition
])
m_weights = np.array([
    1.25,   # goals (5 pts)
    0.75,   # assists (3 pts)
    1.5,    # penalty_share
    1.5,    # expected goals
    1.5,    # expected assists
    0.5,    # def_contribution_rate (2 pts)
    0.25,   # clean_sheet (1 pt)
    0.5,    # bonus
    2.0,    # form
    2.0,    # minute_percentage
    0.5,    # record
   -1.0,    # opposition
])

d_weights = np.array([
    1.5,    # goals (6 pts)
    0.75,   # assists (3 pts)
    0.5,    # def_contribution_rate (2 pts)
    1.0,    # clean_sheet (4 pts)
    0.5,    # bonus
    2.0,    # form
    2.0,    # minute_percentage
    1.0,    # record
   -1.5,    # opposition
])

g_weights = np.array([
   -0.5,    # conceded (-1 per 2 goals)
    1.0,    # clean_sheet (4 pts)
    1.0,    # saves (1 pt per 3)
    1.0,    # bonus
    2.0,    # form
    2.0,    # minute_percentage
    1.0,    # record
   -1.5,    # opposition
])

a_scores = a_scaled @ a_weights
m_scores = m_scaled @ m_weights
d_scores = d_scaled @ d_weights
g_scores = g_scaled @ g_weights

a_order = np.argsort(a_scores)[::-1]
a_order = [i for i in a_order if Attackers[i].available]
for i in a_order[:9]:
    print("Attackers: ", Attackers[i].name)

m_order = np.argsort(m_scores)[::-1]
m_order = [i for i in m_order if Midfielders[i].available]
for i in m_order[:15]:
    print("Midfielders: ", Midfielders[i].name)
d_order = np.argsort(d_scores)[::-1]
d_order = [i for i in d_order if Defenders[i].available]
for i in d_order[:15]:
    print("Defenders: ", Defenders[i].name)
g_order = np.argsort(g_scores)[::-1]
g_order = [i for i in g_order if Goalkeepers[i].available]
for i in g_order[:6]:
    print("Goalkeepers: ", Goalkeepers[i].name)


    

