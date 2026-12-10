import random
import math

random.seed(10)

FUNCTIONS = ['+', '-', '*']
TERMINALS = ['x', '1', '2']

HEAD = 5
TAIL = HEAD + 1
LENGTH = HEAD + TAIL

def random_gene():
    return [
        random.choice(FUNCTIONS + TERMINALS)
        for _ in range(HEAD)
    ] + [
        random.choice(TERMINALS)
        for _ in range(TAIL)
    ]

def decode(gene):
    index = [0]

    def build():
        if index[0] >= len(gene):
            return ('1',)

        symbol = gene[index[0]]
        index[0] += 1

        if symbol in FUNCTIONS:
            left = build()
            right = build()
            return (symbol, left, right)

        return (symbol,)

    return build()

def evaluate(tree, x):
    if tree[0] == 'x':
        return x

    if tree[0] == '1':
        return 1

    if tree[0] == '2':
        return 2

    a = evaluate(tree[1], x)
    b = evaluate(tree[2], x)

    if tree[0] == '+':
        return a + b
    elif tree[0] == '-':
        return a - b
    else:
        return a * b

def fitness(gene):
    tree = decode(gene)
    error = 0

    for x in [-2, -1, 0, 1, 2]:
        target = x * x + 1

        try:
            prediction = evaluate(tree, x)

            if abs(prediction) > 1e6:
                return 1e9

            error += (prediction - target) ** 2

        except (OverflowError, ValueError):
            return 1e9

    return error

def crossover(p1, p2):
    point = random.randint(1, LENGTH - 1)

    return p1[:point] + p2[point:]

def mutate(gene):
    child = gene[:]

    for i in range(LENGTH):
        if random.random() < 0.1:
            if i < HEAD:
                child[i] = random.choice(
                    FUNCTIONS + TERMINALS
                )
            else:
                child[i] = random.choice(TERMINALS)

    return child

population = [random_gene() for _ in range(100)]

for generation in range(100):

    new_population = []

    for _ in range(100):

        p1 = min(
            random.sample(population, 3),
            key=fitness
        )

        p2 = min(
            random.sample(population, 3),
            key=fitness
        )

        child = crossover(p1, p2)
        child = mutate(child)

        new_population.append(child)

    population = new_population

best = min(population, key=fitness)

print("Best chromosome:", best)
print("Expression tree:", decode(best))
print("Prediction error:", fitness(best))
