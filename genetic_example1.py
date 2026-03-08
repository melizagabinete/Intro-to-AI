import random

print("Target Number Guessing Simulation\n")

target = 25 
def random_guess():
    return random.randint(0, 50)
def fitness(guess):
    return abs(target - guess)  
population = [random_guess() for _ in range(6)]

for generation in range(20):
    population = sorted(population, key=fitness)
    best = population[0]

    print(f"Generation {generation}: Best guess = {best} | Distance from target = {fitness(best)}")

    if best == target:
        print("\nNumber guessed successfully!")
        break
    parent1, parent2 = population[:2]
    child = (parent1 + parent2) // 2
    population[-1] = child

# final result
print(f"\nTarget Number: {target}")
print(f"Final Best Guess: {population[0]} | Distance = {fitness(population[0])}")