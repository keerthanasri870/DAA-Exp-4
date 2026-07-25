import heapq

# Directed weighted graph: (source, destination, weight)
edges = [
    (0, 1, 4),
    (0, 2, 1),
    (2, 1, 2),
    (1, 3, 1),
    (2, 3, 5),
    (3, 4, 3),
    (1, 4, 7),
    (4, 5, 2),
    (3, 5, 4)
]

vertices = 6
source = 0

# Build adjacency list
graph = [[] for _ in range(vertices)]
for u, v, weight in edges:
    graph[u].append((v, weight))


def dijkstra(graph, source):
    distance = [float("inf")] * len(graph)
    previous = [None] * len(graph)
    distance[source] = 0

    priority_queue = [(0, source)]  # (distance, vertex)

    while priority_queue:
        current_distance, u = heapq.heappop(priority_queue)

        if current_distance > distance[u]:
            continue

        for v, weight in graph[u]:
            new_distance = current_distance + weight

            if new_distance < distance[v]:
                distance[v] = new_distance
                previous[v] = u
                heapq.heappush(priority_queue, (new_distance, v))

    return distance, previous


def get_path(previous, destination):
    path = []
    current = destination

    while current is not None:
        path.append(current)
        current = previous[current]

    return path[::-1]


distances, previous = dijkstra(graph, source)

print(f"Shortest paths from source vertex {source}:\n")

for destination in range(vertices):
    if distances[destination] == float("inf"):
        print(f"To {destination}: No path")
    else:
        path = get_path(previous, destination)
        print(
            f"To {destination}: Distance = {distances[destination]}, "
            f"Path = {' -> '.join(map(str, path))}"
        )