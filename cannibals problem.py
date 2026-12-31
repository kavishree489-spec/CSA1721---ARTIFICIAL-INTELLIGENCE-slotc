# Missionaries and Cannibals Problem

def safe(m, c):
    return (m == 0 or m >= c) and (3-m == 0 or 3-m >= 3-c)

def solve():
    queue = [((3, 3, 1), [])]
    visited = []

    while queue:
        state, path = queue.pop(0)
        m, c, boat = state

        if state == (0, 0, 0):
            print("Solution Path:")
            for step in path + [state]:
                print(step)
            return

        if state in visited:
            continue

        visited.append(state)

        moves = [(1, 0), (2, 0), (0, 1),
                 (0, 2), (1, 1)]

        for x, y in moves:
            if boat == 1:
                new = (m-x, c-y, 0)
            else:
                new = (m+x, c+y, 1)

            if 0 <= new[0] <= 3 and 0 <= new[1] <= 3:
                if safe(new[0], new[1]) and new not in visited:
                    queue.append((new, path + [state]))

solve()
