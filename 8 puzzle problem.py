# 8 PUZZLE PROBLEM

from heapq import *

def solve(start, goal):
    q = [(0, start)]
    visited = set()

    while q:
        cost, state = heappop(q)

        if state == goal:
            print("Goal Reached:", state)
            return

        if state in visited:
            continue

        visited.add(state)
        z = state.index(0)

        for n in [z-3, z+3, z-1, z+1]:
            if 0 <= n < 9 and (n//3 == z//3 or n%3 == z%3):
                s = list(state)
                s[z], s[n] = s[n], s[z]
                s = tuple(s)

                if s not in visited:
                    h = sum(s[i] != goal[i] and s[i] != 0
                            for i in range(9))
                    heappush(q, (cost+1+h, s))

    print("No Solution")

start = (1,2,3,4,0,6,7,5,8)
goal = (1,2,3,4,5,6,7,8,0)

solve(start, goal)
