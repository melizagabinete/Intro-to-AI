from itertools import combinations

print("\n===== Apriori Example 1 =====")
print("Shopee Cart Product Analysis\n")

transactions = [
    ["phone case", "screen protector", "charger"],
    ["phone case", "charger"],
    ["screen protector", "charger"],
    ["phone case", "screen protector"]
]

min_support = 2

items = set(item for t in transactions for item in t)

for i in range(1, len(items)+1):
    for combo in combinations(items, i):
        count = sum(1 for t in transactions if set(combo).issubset(t))
        if count >= min_support:
            print(f"Itemset: {combo} | Support: {count}")