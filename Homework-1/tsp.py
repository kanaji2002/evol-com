## - Please submit tsp.py (solve tsp with SA)
## - Please submit jssp.py (solve jssp with GA)


import random
import matplotlib.pyplot as plt
import numpy as np
import math


N_CITIES = 10
random.seed(42)
cities = [(random.uniform(0, 100), random.uniform(0, 100)) for _ in range(N_CITIES)]



print(cities)
plt.scatter(*zip(*cities))
for i, (x, y) in enumerate(cities, start=0):
    plt.annotate(str(i), (x, y), xytext=(5, 5), textcoords="offset points")
plt.title("Randomly Generated Cities")
plt.xlabel("X Coordinate")
plt.ylabel("Y Coordinate")
plt.grid()
plt.show()

def distance(a,b):
    x=(a[0]-b[0])
    y=(a[1]-b[1])
    return math.sqrt(x**2+y**2)

dist_matrix = []
for i in range(N_CITIES):
    row = []
    for j in range(N_CITIES):
        row.append(distance(cities[i], cities[j]))
    dist_matrix.append(row)


dist_matrix = np.array(dist_matrix)
print("距離行列:")
print(dist_matrix)


def create_individual():
    route = list(range(N_CITIES))
    random.shuffle(route)
    return route

def evaluate(individual):
    total_distance = sum(
        dist_matrix[individual[i], individual[(i + 1)]]
        for i in range(N_CITIES - 1) 

    )
    total_distance += dist_matrix[individual[-1], individual[0]]
        
    return total_distance

# Neighbor Solution
def generate_neighbor(individual):
    neighbor = individual.copy()

    i, j = random.sample(range(N_CITIES), 2)

    neighbor[i], neighbor[j] = neighbor[j], neighbor[i]

    return neighbor


# 焼きなまし法(SA)
# T_min : 探索終了時の温度
# alpha : 温度の減衰率

T = 1000
alpha = 0.98
T_min = 0.01

current = create_individual()
best = current.copy()
print("Initial distance:", evaluate(current))
while T > T_min:
    neighbor = generate_neighbor(current)

    current_cost = evaluate(current)
    neighbor_cost = evaluate(neighbor)

    delta = neighbor_cost - current_cost

    # 新しい経路を採用するか判定
    if delta < 0 or random.random() < math.exp(-delta / T):
        current = neighbor

    # 最良経路を更新
    if evaluate(current) < evaluate(best):
        best = current.copy()

    T = T * alpha
print("Best route:", best)
print("Best distance:", evaluate(best))

best_route = best + [best[0]]

route_x = [cities[i][0] for i in best_route]
route_y = [cities[i][1] for i in best_route]

plt.figure()
plt.plot(route_x, route_y, marker="o")

for i, (x, y) in enumerate(cities):
    plt.annotate(str(i), (x, y))

plt.title("Simulated Annealing Result")
plt.grid()
plt.show()