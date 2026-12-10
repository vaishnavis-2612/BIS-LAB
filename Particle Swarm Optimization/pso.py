import random

random.seed(10)

def f(x):
    return x * x

n = 20
particles = [random.uniform(-10, 10) for _ in range(n)]
velocities = [random.uniform(-1, 1) for _ in range(n)]

pbest = particles[:]
gbest = min(particles, key=f)

w = 0.7
c1 = 1.5
c2 = 1.5

for iteration in range(100):
    for i in range(n):

        r1 = random.random()
        r2 = random.random()

        velocities[i] = (
            w * velocities[i]
            + c1 * r1 * (pbest[i] - particles[i])
            + c2 * r2 * (gbest - particles[i])
        )

        particles[i] += velocities[i]
        particles[i] = max(-10, min(10, particles[i]))

        if f(particles[i]) < f(pbest[i]):
            pbest[i] = particles[i]

    gbest = min(pbest, key=f)

print("Best position:", round(gbest, 5))
print("Minimum value:", round(f(gbest), 5))
