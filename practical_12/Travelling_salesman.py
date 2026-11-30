import time
from itertools import permutations

n = int(input("Enter number of cities: "))

print("Enter the cost matrix:")
cost = []
for i in range(n):
    row = list(map(int, input().split()))
    cost.append(row)

start_time = time.time()

min_cost = float('inf')
best_path = None

for path in permutations(range(1, n)):
    current_path = (0,) + path + (0,)
    total_cost = 0

    for i in range(n):
        total_cost += cost[current_path[i]][current_path[i + 1]]

    if total_cost < min_cost:
        min_cost = total_cost
        best_path = current_path

end_time = time.time()

print("\nMinimum Cost:", min_cost)
print("Best Path:", " -> ".join(str(city + 1) for city in best_path))
print("Execution Time:", end_time - start_time, "seconds")
