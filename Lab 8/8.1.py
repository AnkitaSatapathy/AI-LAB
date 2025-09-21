import heapq
def best_first_search(maze, start, end):
    rows, cols = len(maze), len(maze[0])
    directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]  
    priority_queue = []
    heapq.heappush(priority_queue, (0, start, [start]))  
    visited = set([start])
    nodes_explored = 0
    def heuristic(cell):
        return abs(cell[0] - end[0]) + abs(cell[1] - end[1]) 
    while priority_queue:
        _, (x, y), path = heapq.heappop(priority_queue)
        nodes_explored += 1    
        if (x, y) == end:
            return path, nodes_explored, len(path)      
        for dx, dy in directions:
            nx, ny = x + dx, y + dy
            if 0 <= nx < rows and 0 <= ny < cols and maze[nx][ny] == 1 and (nx, ny) not in visited:
                visited.add((nx, ny))
                heapq.heappush(priority_queue, (heuristic((nx, ny)), (nx, ny), path + [(nx, ny)]))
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
best_path, best_explored, best_count = best_first_search(maze, start, end)
print("Best-First Search Path:", best_path)
print("Best-First Search Distance:", best_count - 1)
print("Best-First Search Nodes Explored:", best_explored)
