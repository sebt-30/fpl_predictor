import numpy as np
from base import players    
Attackers = []
for p in players:
    if p.position == "Attacker":
        Attackers.append(p)
    features = np.array([p.position_features() for p in Attackers])
    print(features.shape)

