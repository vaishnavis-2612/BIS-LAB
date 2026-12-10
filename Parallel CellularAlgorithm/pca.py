import random
from concurrent.futures import ThreadPoolExecutor

random.seed(10)

def fitness(x):
    return -(x - 5) ** 2 + 20

size = 4
population = [
    [random.uniform(0, 10) for _ in range(size)]
    for _ in range(size)
]

def update_cell(args):
    i, j, old_grid = args

    neighbors = [
        old_grid[i][j],
        old_grid[(i + 1) % size][j],
        old_grid[(i - 1) % size][j],
        old_grid[i][(j + 1) % size],
        old_grid[i][(j - 1) % size]
    ]

    leader = max(neighbors, key=fitness)

    candidate = leader + random.gauss(0, 0.5)
    candidate = max(0, min(10, candidate))

    if fitness(candidate) > fitness(old_grid[i][j]):
        return candidate

    return old_grid[i][j]

for generation in range(100):

    old_grid = [row[:] for row in population]

    tasks = [
        (i, j, old_grid)
        for i in range(size)
        for j in range(size)
    ]

    with ThreadPoolExecutor() as executor:
        results = list(executor.map(update_cell, tasks))

    for index, value in enumerate(results):
        population[index // size][index % size] = value

best = max(
    [x for row in population for x in row],
    key=fitness
)

print("Optimal position:", round(best, 4))
print("Maximum efficiency:", round(fitness(best), 4))
