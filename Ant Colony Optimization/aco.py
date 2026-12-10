import random

random.seed(10)

graph = {
    'A': {'B': 2, 'C': 4},
    'B': {'A': 2, 'C': 1, 'D': 5},
    'C': {'A': 4, 'B': 1, 'D': 2},
    'D': {'B': 5, 'C': 2}
}

pheromone = {
    (u, v): 1.0
    for u in graph
    for v in graph[u]
}

alpha = 1
beta = 2
evaporation = 0.5

best_path = None
best_distance = float('inf')

for iteration in range(100):

    routes = []

    for ant in range(10):
        path = ['A']
        current = 'A'

        while current != 'D':
            choices = [
                city for city in graph[current]
                if city not in path
            ]

            if not choices:
                break

            weights = [
                pheromone[(current, city)] ** alpha
                * (1 / graph[current][city]) ** beta
                for city in choices
            ]

            next_city = random.choices(
                choices, weights=weights
            )[0]

            path.append(next_city)
            current = next_city

        if path[-1] == 'D':
            distance = sum(
                graph[path[i]][path[i + 1]]
                for i in range(len(path) - 1)
            )

            routes.append((path, distance))

            if distance < best_distance:
                best_distance = distance
                best_path = path

    for edge in pheromone:
        pheromone[edge] *= (1 - evaporation)

    for path, distance in routes:
        deposit = 1 / distance

        for i in range(len(path) - 1):
            edge = (path[i], path[i + 1])
            reverse = (path[i + 1], path[i])

            pheromone[edge] += deposit
            pheromone[reverse] += deposit

print("Best route:", best_path)
print("Shortest distance:", best_distance)
