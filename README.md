# AI Algorithms Demonstration

## Examples

### A* Algorithm Examples
#### Example 1: City Route Finding
Finds the shortest path from Kabacan to CDO through multiple cities.

**Source:** `astar_example1.py`

**Output:**
```
Route Found:
Kabacan → Midsayap → Iligan → CDO
```
![A* Example 1](./screenshots/astar-ex1.png)

---

#### Example 2: Food Delivery Route
Finds the shortest delivery route from Janice to Meliza.

**Source:** `astar_example2.py`

**Output:**
```
Delivery Route:
Janice → Arellano St. → Meliza
```
![A* Example 2](./screenshots/astar-ex2.png)

---

### Apriori Algorithm Examples
#### Example 1: Shopee Cart Analysis
Analyzes shopping cart data to find frequently bought together products.

**Source:** `apriori_example1.py`

**Output:**
```
Itemset: ('phone case',) | Support: 3
Itemset: ('charger',) | Support: 3
Itemset: ('screen protector',) | Support: 3
Itemset: ('phone case', 'charger') | Support: 2
Itemset: ('phone case', 'screen protector') | Support: 2
Itemset: ('screen protector', 'charger') | Support: 2
```

![Apriori Example 1](./screenshots/apriori-ex1.png)

---

#### Example 2: Coffee Shop Order Patterns
Discovers which items are frequently ordered together at a coffee shop.

**Source:** `apriori_example2.py`

**Output:**
```
Itemset: ('coffee',) | Support: 4
Itemset: ('cake',) | Support: 3
Itemset: ('coffee', 'cake') | Support: 3
Itemset: ('coffee', 'sandwich') | Support: 2
Itemset: ('coffee', 'cake', 'sandwich') | Support: 2
```

![Apriori Example 2](./screenshots/apriori-ex2.png)

---

### Genetic Algorithm Examples
#### Example 1: Target Number Guessing
Uses genetic algorithm to guess the target number (25) from 0-50.

**Source:** `genetic_example1.py`

**Output:**
```
Generation 0: Best guess = 22 | Distance from target = 3
Generation 1: Best guess = 24 | Distance from target = 1
Generation 2: Best guess = 25 | Distance from target = 0

Number guessed successfully!
Target Number: 25
Final Best Guess: 25 | Distance = 0
```

![Genetic Algorithm Example 1](./screenshots/geneticalgo-ex1.png)

---

#### Example 2: Password Guessing
Uses genetic algorithm with mutation to crack the password "HELLO".

**Source:** `genetic_example2.py`

**Output:**
```
Generation 0: Best Guess = HXLLA | Matches = 3/5
Generation 1: Best Guess = HELLA | Matches = 4/5
Generation 2: Best Guess = HELLO | Matches = 5/5

Password guessed successfully!
Target Password: HELLO
Final Best Guess: HELLO | Matches = 5/5
```

![Genetic Algorithm Example 2 - Part 1](./screenshots/geneticalgo-ex2part1.png)

![Genetic Algorithm Example 2 - Part 2](./screenshots/geneticalgo-ex2part2.png)

---

## Summary

| Algorithm | Purpose | Use Case |
|-----------|---------|----------|
| A* | Pathfinding | Navigation, Games, Robotics |
| Apriori | Association Rule Mining | Market Basket Analysis, Recommendations |
| Genetic Algorithm | Optimization | Scheduling, Machine Learning, Problem Solving |

