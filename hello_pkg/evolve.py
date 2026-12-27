import random
import string

TARGET = "Hello World"
GENES = string.printable[:95]


def fitness(text):
    return -sum(abs(ord(a) - ord(b)) for a, b in zip(text, TARGET))


def mutate(text):
    chars = list(text)
    for i in range(len(chars)):
        if random.random() < 0.02:
            chars[i] = random.choice(GENES)
    return "".join(chars)


def crossover(a, b):
    point = random.randrange(len(TARGET))
    return a[:point] + b[point:]


def evolve(population_size=200):
    population = ["".join(random.choice(GENES) for _ in TARGET)
                  for _ in range(population_size)]
    generation = 0
    while True:
        population.sort(key=fitness, reverse=True)
        best = population[0]
        if generation % 50 == 0 or best == TARGET:
            print(f"generation {generation}: {best!r} fitness {fitness(best)}")
        if best == TARGET:
            return best, generation
        elites = population[:10]
        parents = population[:50]
        children = [mutate(crossover(random.choice(parents),
                                      random.choice(parents)))
                    for _ in range(population_size - len(elites))]
        population = elites + children
        generation += 1
