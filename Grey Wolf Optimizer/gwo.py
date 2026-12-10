import random

random.seed(10)

def fitness(x):
    return -(x - 30) ** 2 + 100

n = 20
wolves = [random.uniform(0, 90) for _ in range(n)]

for iteration in range(100):

    wolves.sort(key=fitness, reverse=True)

    alpha = wolves[0]
    beta = wolves[1]
    delta = wolves[2]

    a = 2 - 2 * iteration / 100

    new_wolves = []

    for wolf in wolves:

        positions = []

        for leader in [alpha, beta, delta]:
            r1 = random.random()
            r2 = random.random()

            A = 2 * a * r1 - a
            C = 2 * r2

            D = abs(C * leader - wolf)
            X = leader - A * D

            positions.append(X)

        new_position = sum(positions) / 3
        new_position = max(0, min(90, new_position))

        new_wolves.append(new_position)

    wolves = new_wolves

best = max(wolves, key=fitness)

print("Optimal panel angle:", round(best, 4))
print("Maximum energy score:", round(fitness(best), 4))
