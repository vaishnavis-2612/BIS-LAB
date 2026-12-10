import random

random.seed(10)

productivity = [10, 15, 8, 12, 20]
cost = [2, 3, 1, 4, 5]
budget = 8
n = len(cost)

def fitness(chromosome):
    total_cost = sum(chromosome[i] * cost[i] for i in range(n))
    total_productivity = sum(
        chromosome[i] * productivity[i] for i in range(n)
    )

    if total_cost > budget:
        return 0

    return total_productivity

def create_individual():
    return [random.randint(0, 1) for _ in range(n)]

def crossover(p1, p2):
    point = random.randint(1, n - 1)
    return p1[:point] + p2[point:]

def mutate(child):
    for i in range(n):
        if random.random() < 0.1:
            child[i] = 1 - child[i]

def solve():
    population = [create_individual() for _ in range(30)]

    for generation in range(100):
        new_population = []

        for _ in range(30):
            p1 = max(random.sample(population, 3), key=fitness)
            p2 = max(random.sample(population, 3), key=fitness)

            child = crossover(p1, p2)
            mutate(child)
            new_population.append(child)

        population = new_population

    best = max(population, key=fitness)

    print("Best assignment:", best)
    print("Maximum productivity:", fitness(best))
    print("Total cost:", sum(best[i] * cost[i] for i in range(n)))

solve()
