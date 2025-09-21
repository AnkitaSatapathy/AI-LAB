from collections import deque
def shortest_path(maze, start, end):
    rows, cols = len(maze), len(maze[0])
    directions = [(-1, 0), (1, 0), (0, -1), (0, 1),  
                  (-1, -1), (-1, 1), (1, -1), (1, 1)]  
    queue = deque([(start[0], start[1], 0, [start])])  
    visited = set()
    visited.add(start)
    while queue:
        r, c, dist, path = queue.popleft()
        if (r, c) == end:
            print("Shortest Path:", path)
            return dist  
        for dr, dc in directions:
            nr, nc = r + dr, c + dc  
            if 0 <= nr < rows and 0 <= nc < cols and maze[nr][nc] == 1 and (nr, nc) not in visited:
                visited.add((nr, nc))
                queue.append((nr, nc, dist + 1, path + [(nr, nc)]))  
    return -1 
maze = [
    [1, 1, 0, 1],
    [0, 1, 1, 0],
    [1, 1, 1, 1],
    [0, 0, 1, 1]
]
start = (0, 0)
end = (3, 3)
distance = shortest_path(maze, start, end)
if distance != -1:
    print("Shortest Distance:", distance)
else:
    print("No valid path found.")
