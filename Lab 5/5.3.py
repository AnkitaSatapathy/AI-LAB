from collections import deque
def bfs_shortest_path(maze, start, end):
    rows, cols = len(maze), len(maze[0])
    directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]  
    queue = deque([(start, [start])])
    visited = set([start])
    nodes_explored = 0
    while queue:
        (x, y), path = queue.popleft()
        nodes_explored += 1
        if (x, y) == end:
            return path, nodes_explored, len(path)  
        for dx, dy in directions:
            nx, ny = x + dx, y + dy
            if 0 <= nx < rows and 0 <= ny < cols and maze[nx][ny] == 1 and (nx, ny) not in visited:
                visited.add((nx, ny))
                queue.append(((nx, ny), path + [(nx, ny)]))
    return None, nodes_explored, 0  

def dfs_find_any_path(maze, start, end):
    rows, cols = len(maze), len(maze[0])
    directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]  
    stack = [(start, [start])]
    visited = set()
    nodes_explored = 0
    while stack:
        (x, y), path = stack.pop()
        nodes_explored += 1
        if (x, y) == end:
            return path, nodes_explored, len(path) 
        if (x, y) not in visited:
            visited.add((x, y))
            for dx, dy in directions:
                nx, ny = x + dx, y + dy
                if 0 <= nx < rows and 0 <= ny < cols and maze[nx][ny] == 1:
                    stack.append(((nx, ny), path + [(nx, ny)]))
    return None, nodes_explored, 0  

maze = [
    [1, 0, 1, 1, 1],
    [1, 0, 1, 0, 1],
    [1, 1, 1, 0, 1],
    [0, 0, 1, 1, 1],
    [1, 1, 1, 0, 1]
]
start = (0, 0)
end = (4, 4)

bfs_path, bfs_explored, bfs_count = bfs_shortest_path(maze, start, end)
print("BFS Shortest Path:", bfs_path)
print("BFS Shortest distance:", bfs_count-1)
print("BFS Nodes Explored:", bfs_explored)

dfs_path, dfs_explored, dfs_count = dfs_find_any_path(maze, start, end)
print("DFS Any Path:", dfs_path)
print("DFS shortest distance:", dfs_count-1)
print("DFS Nodes Explored:", dfs_explored)