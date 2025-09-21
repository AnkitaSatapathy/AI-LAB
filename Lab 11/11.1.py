import heapq
import numpy as np
import matplotlib.pyplot as plt

def heuristic(a, b, method="manhattan"):
    if method == "manhattan":
        return abs(a[0] - b[0]) + abs(a[1] - b[1])
    elif method == "euclidean":
        return np.sqrt((a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2)
    
def astar(grid, start, goal, diagonal=False):
    rows, cols = len(grid), len(grid[0])
    moves = [(0, 1), (1, 0), (0, -1), (-1, 0)]  
    if diagonal:
        moves += [(1, 1), (-1, -1), (1, -1), (-1, 1)]  
    heuristic_method = "euclidean" if diagonal else "manhattan"
    open_set = [(0, start)]
    g_score = {start: 0}
    came_from = {}
    while open_set:
        _, current = heapq.heappop(open_set)
        if current == goal:
            path = []
            while current in came_from:
                path.append(current)
                current = came_from[current]
            return path[::-1]
        for move in moves:
            neighbor = (current[0] + move[0], current[1] + move[1])
            if 0 <= neighbor[0] < rows and 0 <= neighbor[1] < cols and grid[neighbor[0]][neighbor[1]] == 0:
                temp_g_score = g_score[current] + (np.sqrt(2) if diagonal and move[0] != 0 and move[1] != 0 else 1)
                if neighbor not in g_score or temp_g_score < g_score[neighbor]:
                    g_score[neighbor] = temp_g_score
                    priority = temp_g_score + heuristic(neighbor, goal, heuristic_method)
                    heapq.heappush(open_set, (priority, neighbor))
                    came_from[neighbor] = current
    return []

def bfs(grid, start, goal):
    rows, cols = len(grid), len(grid[0])
    queue = [start]
    came_from = {start: None}
    while queue:
        current = queue.pop(0)
        if current == goal:
            path = []
            while current:
                path.append(current)
                current = came_from[current]
            return path[::-1]
        for move in [(0, 1), (1, 0), (0, -1), (-1, 0)]:
            neighbor = (current[0] + move[0], current[1] + move[1])
            if 0 <= neighbor[0] < rows and 0 <= neighbor[1] < cols and grid[neighbor[0]][neighbor[1]] == 0 and neighbor not in came_from:
                queue.append(neighbor)
                came_from[neighbor] = current
    return []

def ucs(grid, start, goal):
    rows, cols = len(grid), len(grid[0])
    open_set = [(0, start)]
    g_score = {start: 0}
    came_from = {}
    while open_set:
        cost, current = heapq.heappop(open_set)
        if current == goal:
            path = []
            while current in came_from:
                path.append(current)
                current = came_from[current]
            return path[::-1]
        for move in [(0, 1), (1, 0), (0, -1), (-1, 0)]:
            neighbor = (current[0] + move[0], current[1] + move[1])
            if 0 <= neighbor[0] < rows and 0 <= neighbor[1] < cols and grid[neighbor[0]][neighbor[1]] == 0:
                temp_g_score = g_score[current] + 1
                if neighbor not in g_score or temp_g_score < g_score[neighbor]:
                    g_score[neighbor] = temp_g_score
                    heapq.heappush(open_set, (temp_g_score, neighbor))
                    came_from[neighbor] = current
    return []

def plot_path(grid, path, title):
    plt.figure(figsize=(6, 6))
    plt.imshow(grid, cmap='gray_r')
    for (x, y) in path:
        plt.scatter(y, x, c='red', s=100)
    plt.scatter(path[0][1], path[0][0], c='blue', s=200, label='Start')
    plt.scatter(path[-1][1], path[-1][0], c='green', s=200, label='Goal')
    plt.legend()
    plt.title(title)
    plt.show()

grid = np.array([
    [0, 0, 0, 0, 1, 0, 0, 0],
    [0, 1, 1, 0, 1, 0, 1, 0],
    [0, 0, 0, 0, 0, 0, 1, 0],
    [0, 1, 1, 1, 1, 0, 1, 0],
    [0, 0, 0, 0, 0, 0, 0, 0]
])
start, goal = (0, 0), (4, 7)
astar_path = astar(grid, start, goal, diagonal=False)
astar_diag_path = astar(grid, start, goal, diagonal=True)
bfs_path = bfs(grid, start, goal)
ucs_path = ucs(grid, start, goal)
plot_path(grid, astar_path, "A* (Manhattan)")
plot_path(grid, astar_diag_path, "A* (Euclidean)")
plot_path(grid, bfs_path, "BFS")
plot_path(grid, ucs_path, "Uniform Cost Search")

