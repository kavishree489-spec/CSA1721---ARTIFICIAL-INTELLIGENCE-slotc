#travelling salesman problem

import itertools

cities = ['A', 'B', 'C']

distance = {
    ('A', 'B'): 10,
    ('A', 'C'): 15,
    ('B', 'C'): 20
}

min_cost = 999
best_route = []

for route in itertools.permutations(cities[1:]):
    path = ['A'] + list(route) + ['A']
    cost = 0

    for i in range(len(path)-1):
        a = path[i]
        b = path[i+1]

        if (a, b) in distance:
            cost += distance[(a, b)]
        else:
            cost += distance[(b, a)]

    if cost < min_cost:
        min_cost = cost
        best_route = path

print("Shortest Route:", best_route)
print("Minimum Distance:", min_cost)
