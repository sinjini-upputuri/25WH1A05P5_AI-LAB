rows = 5
cols = 5

# 0 = open path, 1 = wall
grid = [
    [ 0, 0, 1, 0, 0 ],
    [ 0, 0, 1, 0, 1 ],
    [ 1, 0, 0, 0, 0 ],
    [ 1, 1, 1, 0, 1 ],
    [ 0, 0, 0, 0, 0 ]
]

# Take start and goal from the user
start_r = int(input("Start row: "))
start_c = int(input("Start col: "))
goal_r = int(input("Goal row: "))
goal_c = int(input("Goal col: "))

start = (start_r, start_c)
goal = (goal_r, goal_c)

queue = [(start, [start])]
seen = [start]
moves = [(-1, 0), (1, 0), (0, -1), (0, 1)]
shortest_path = []

while len(queue) > 0:
    pos, path = queue.pop(0)

    if pos == goal:
        shortest_path = path
        break

    r, c = pos
    for dr, dc in moves:
        nr = r + dr
        nc = c + dc

        if 0 <= nr < rows and 0 <= nc < cols:
            if grid[nr][nc] == 0 and (nr, nc) not in seen:
                seen.append((nr, nc))
                queue.append(((nr, nc), path + [(nr, nc)]))

if len(shortest_path) > 0:
    print("Shortest path:", shortest_path)
    print("Steps:", len(shortest_path) - 1)
else:
    print("No path found")
