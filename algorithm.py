#algorithm

graph = {
    'A': [('B', 1), ('C', 3)],
    'B': [('D', 2)],
    'C': [('D', 1)],
    'D': []
}

h = {'A': 4, 'B': 2, 'C': 1, 'D': 0}

open_list = [('A', 0)]
visited = []

while open_list:
    open_list.sort(key=lambda x: x[1] + h[x[0]])

    node, cost = open_list.pop(0)

    if node == 'D':
        print("Goal reached:", node)
        print("Cost:", cost)
        break

    if node not in visited:
        visited.append(node)

        for neighbour, distance in graph[node]:
            open_list.append((neighbour, cost + distance))
