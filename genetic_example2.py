import random
import string

print("\n===== Genetic Algorithm Example =====")
print("Password Guessing Simulation with Mutation\n")

# Target password
target = "HELLO"
letters = string.ascii_uppercase

def random_guess(length):
    return "".join(random.choice(letters) for _ in range(length))
def fitness(s):
    return sum(1 for i in range(len(s)) if s[i] == target[i])
population = [random_guess(len(target)) for _ in range(6)]

generations = 50  
mutation_rate = 0.2  

for generation in range(generations):
    population = sorted(population, key=fitness, reverse=True)
    best = population[0]

    print(f"Generation {generation}: Best Guess = {best} | Matches = {fitness(best)}/{len(target)}")

    if best == target:
        print("\nPassword guessed successfully!")
        break
    parent1, parent2 = population[:2]
    child = "".join(random.choice([parent1[i], parent2[i]]) for i in range(len(target)))
    child = "".join(
        c if random.random() > mutation_rate else random.choice(letters)
        for c in child
    )
    population[-1] = child

# Final output
print(f"\nTarget Password: {target}")
print(f"Final Best Guess: {population[0]} | Matches = {fitness(population[0])}/{len(target)}")