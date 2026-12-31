colors = ['Red', 'Green', 'Blue']

map = {
    'A': ['B', 'C'],
    'B': ['A', 'C'],
    'C': ['A', 'B']
}

result = {}

for area in map:
    for color in colors:
        if all(result.get(n) != color for n in map[area]):
            result[area] = color
            break

print("Map Coloring:")
for area, color in result.items():
    print(area, ":", color)
