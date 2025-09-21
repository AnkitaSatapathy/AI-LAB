from collections import deque
def dfs(grid, start, end):
    rows, cols = len(grid), len(grid[0])
    directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
    stack = [(start[0], start[1], 0)]
    visited = set()
    visited.add((start[0], start[1]))
    shortest_path = float('inf')
    while stack:
        row, col, dist = stack.pop()
        if (row, col) == end:
            shortest_path = min(shortest_path, dist)
            continue  
        for dr, dc in directions:
            new_row, new_col = row + dr, col + dc
            if (0 <= new_row < rows and 0 <= new_col < cols and 
                grid[new_row][new_col] == 1 and (new_row, new_col) not in visited):
                stack.append((new_row, new_col, dist + 1))
                visited.add((new_row, new_col))
    return shortest_path if shortest_path != float('inf') else -1
maze = [
    [1, 0, 1, 1, 1],
    [1, 1, 1, 0, 1],
    [0, 0, 1, 0, 1],
    [1, 1, 1, 1, 1],
    [1, 0, 0, 0, 1]
]
start = (0, 0)
end = (4, 4)
shortest_distance = dfs(maze, start, end)
print(f"Shortest path distance (DFS): {shortest_distance}")
