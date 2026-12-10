import random

random.seed(10)

def f(x):
    return (x - 4) ** 2 + 2

n = 25
pa = 0.25

nests = [random.uniform(-10, 10) for _ in range(n)]

best = min(nests, key=f)

for iteration in range(200):

    for i in range(n):
        step = random.gauss(0, 1)

        new_nest = nests[i] + 0.5 * step
        new_nest = max(-10, min(10, new_nest))

        j = random.randrange(n)

        if f(new_nest) < f(nests[j]):
            nests[j] = new_nest

    # Abandon poor nests
    for i in range(n):
        if random.random() < pa:
            nests[i] = random.uniform(-10, 10)

    current_best = min(nests, key=f)

    if f(current_best) < f(best):
        best = current_best

print("Best solution:", round(best, 5))
print("Minimum cost:", round(f(best), 5))
