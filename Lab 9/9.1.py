import heapq
import networkx as nx
import matplotlib.pyplot as plt
from collections import deque
def uniform_cost_search(graph, start, goal):
    priority_queue = [(0, start)]  
    visited = {start: (0, None)}
    while priority_queue:
        current_cost, current_node = heapq.heappop(priority_queue)    
        if current_node == goal:
            return current_cost, reconstruct_path(visited, start, goal)    
        for neighbor, cost in graph[current_node]:
            total_cost = current_cost + cost
            if neighbor not in visited or total_cost < visited[neighbor][0]:
                visited[neighbor] = (total_cost, current_node)
                heapq.heappush(priority_queue, (total_cost, neighbor)) 
    return None

def breadth_first_search(graph, start, goal):
    queue = deque([start])
    visited = {start: None} 
    while queue:
        current_node = queue.popleft()    
        if current_node == goal:
            return reconstruct_path(visited, start, goal)    
        for neighbor, _ in graph[current_node]:
            if neighbor not in visited:
                visited[neighbor] = current_node
                queue.append(neighbor)
    return None

def reconstruct_path(visited, start, goal):
    path = []
    current = goal
    while current is not None:
        path.append(current)
        current = visited[current][1] if isinstance(visited[current], tuple) else visited[current]
    path.reverse()
    return path

def visualize_graph(graph, ucs_path=None, bfs_path=None):
    G = nx.DiGraph()
    for node, edges in graph.items():
        for neighbor, cost in edges:
            G.add_edge(node, neighbor, weight=cost)
    pos = nx.spring_layout(G)  
    plt.figure(figsize=(8, 6))
    nx.draw(G, pos, with_labels=True, node_color='lightblue', node_size=2000, font_size=15, font_weight='bold',
    edge_color='gray')
    labels = nx.get_edge_attributes(G, 'weight')
    nx.draw_networkx_edge_labels(G, pos, edge_labels=labels, font_size=12)
    if bfs_path:
        bfs_edges = list(zip(bfs_path, bfs_path[1:]))
        nx.draw_networkx_edges(G, pos, edgelist=bfs_edges, edge_color='blue', width=2.5, label="BFS Path")
    if ucs_path:
        ucs_edges = list(zip(ucs_path, ucs_path[1:]))  
        nx.draw_networkx_edges(G, pos, edgelist=ucs_edges, edge_color='red', width=2.5, label="UCS Path")
    plt.legend(["BFS Path (Blue)", "UCS Path (Red)"])
    plt.title("Comparison of UCS vs BFS")
    plt.show()

graph = {
    'A': [('B', 1), ('C', 1)],
    'B': [('F', 10)],
    'C': [('D', 1)],
    'D': [('E', 1)],
    'E': [('F', 1)],
    'F': []
}
start_node = 'A'
goal_node = 'F'
ucs_result = uniform_cost_search(graph, start_node, goal_node)
ucs_path = ucs_result[1] if ucs_result else None
ucs_cost = ucs_result[0] if ucs_result else None
bfs_path = breadth_first_search(graph, start_node, goal_node)
if ucs_path:
    print(f"UCS Path (Least Cost): {' -> '.join(ucs_path)} with total cost {ucs_cost}")
else:
    print("No path found using UCS.")
if bfs_path:
    print(f"BFS Path: {' -> '.join(bfs_path)}")
else:
    print("No path found using BFS.")
visualize_graph(graph, ucs_path, bfs_path)