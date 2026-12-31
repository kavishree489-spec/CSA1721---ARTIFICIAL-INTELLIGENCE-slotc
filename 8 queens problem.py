# WATER JUG PROBLEM

def water_jug():
    x, y = 0, 0

    while x != 2:
        if x == 0:
            x = 4
        elif y != 0:
            y = 0
        else:
            transfer = min(x, 3-y)
            x -= transfer
            y += transfer

        print(x, y)

    print("Goal Reached!")

water_jug()
