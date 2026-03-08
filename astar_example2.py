import heapq

def astar(graph, heuristic, start, goal):
    open_list = [(0, start)]
    came_from = {}
    g_score = {node: float('inf') for node in graph}
    g_score[start] = 0

    while open_list:
        _, current = heapq.heappop(open_list)

        if current == goal:
            path = []
            while current in came_from:
                path.append(current)
                current = came_from[current]
            path.append(start)
            return path[::-1]

        for neighbor, cost in graph[current].items():
            temp = g_score[current] + cost
            if temp < g_score[neighbor]:
                came_from[neighbor] = current
                g_score[neighbor] = temp
                priority = temp + heuristic.get(neighbor, 0)
                heapq.heappush(open_list, (priority, neighbor))

    return None


print("\n===== A* Example 2 =====")
print("Food Delivery Shortest Route\n")

graph = {
    "Janice": {"Matalam St.": 2, "Arellano St.": 4},
    "Matalam St.": {"Janice": 2, "Meliza": 5},
    "Arellano St.": {"Janice": 4, "Meliza": 1},
    "Meliza": {}
}

heuristic = {
    "Janice": 6,
    "Matalam St.": 4,
    "Arellano St.": 2,
    "Meliza": 0
}

path = astar(graph, heuristic, "Janice", "Meliza")

print("Delivery Route:")
print(" → ".join(path))