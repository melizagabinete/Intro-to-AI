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


print("\n===== A* Example 1 =====")
print("Shortest Path: Kabacan → CDO\n")

graph = {
    "Kabacan": {"Kidapawan": 30, "Midsayap": 40},
    "Kidapawan": {"Kabacan": 30, "Digos": 70},
    "Midsayap": {"Kabacan": 40, "Iligan": 90},
    "Digos": {"Kidapawan": 70, "CDO": 120},
    "Iligan": {"Midsayap": 90, "CDO": 80},
    "CDO": {}
}

heuristic = {
    "Kabacan": 150,
    "Kidapawan": 120,
    "Midsayap": 100,
    "Digos": 60,
    "Iligan": 40,
    "CDO": 0
}

path = astar(graph, heuristic, "Kabacan", "CDO")

print("Route Found:")
print(" → ".join(path))