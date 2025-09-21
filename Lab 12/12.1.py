import heapq
import time
import networkx as nx
import matplotlib.pyplot as plt
from collections import deque
def generate_graph():
    G = nx.Graph()
    edges = {
        'S': {'A':6, 'B':5,'C':10},
        'A': {'S': 6, 'E': 6},
        'B': {'S': 5, 'E': 6, 'D': 7},
        'C': {'S': 10, 'D': 6},
        'D': {'C': 6, 'B': 7, 'F':6},
        'E': {'A': 6, 'B': 6, 'F':4},
        'F': {'E': 4, 'D': 6, 'G':3},
        'G': {'F': 3}
    }
    for node, neighbors in edges.items():
        for neighbor, weight in neighbors.items():
            G.add_edge(node, neighbor, weight=weight)
    return G, edges

def bfs(graph, start, goal):
    queue = deque([(start, [start])])
    explored = set()
    while queue:
        node, path = queue.popleft()
        if node in explored:
            continue
        explored.add(node)
        if node == goal:
            return path, len(explored)
        for neighbor in graph[node]:
            queue.append((neighbor, path + [neighbor]))
    return None, len(explored)

def dfs(graph, start, goal):
    stack = [(start, [start])]
    explored = set()
    while stack:
        node, path = stack.pop()
        if node in explored:
            continue
        explored.add(node)
        if node == goal:
            return path, len(explored)
        for neighbor in graph[node]:
            stack.append((neighbor, path + [neighbor]))
    return None, len(explored)

def uniform_cost_search(graph, start, goal):
    queue = [(0, start, [start])]
    explored = {}
    while queue:
        cost, node, path = heapq.heappop(queue)
        if node in explored and explored[node] <= cost:
            continue
        explored[node] = cost
        if node == goal:
            return path, len(explored)
        for neighbor, weight in graph[node].items():
            heapq.heappush(queue, (cost + weight, neighbor, path + [neighbor]))
    return None, len(explored)

def best_first_search(graph, start, goal, heuristic):
    queue = [(heuristic[start], start, [start])]
    explored = set()
    while queue:
        _, node, path = heapq.heappop(queue)
        if node in explored:
            continue
        explored.add(node)
        if node == goal:
            return path, len(explored)
        for neighbor in graph[node]:
            heapq.heappush(queue, (heuristic[neighbor], neighbor, path + [neighbor]))      
    return None, len(explored)

def a_star_search(graph, start, goal, heuristic):
    queue = [(0 + heuristic[start], 0, start, [start])]
    explored = {}
    while queue:
        _, cost, node, path = heapq.heappop(queue)
        if node in explored and explored[node] <= cost:
            continue
        explored[node] = cost
        if node == goal:
            return path, len(explored)                                           
        for neighbor, weight in graph[node].items():
            g = cost + weight
            f = g + heuristic[neighbor]
            heapq.heappush(queue, (f, g, neighbor, path + [neighbor]))
    return None, len(explored)

def bidirectional_bfs(graph, start, goal):
    if start == goal:
        return [start], 1 
    forward_queue = deque([(start, [start])])
    backward_queue = deque([(goal, [goal])])
    forward_explored = {start: [start]}
    backward_explored = {goal: [goal]}
    while forward_queue and backward_queue:
        if forward_queue:
            f_node, f_path = forward_queue.popleft()
            for neighbor in graph[f_node]:
                if neighbor not in forward_explored:
                    forward_explored[neighbor] = f_path + [neighbor]
                    forward_queue.append((neighbor, f_path + [neighbor]))
                    if neighbor in backward_explored:
                        return forward_explored[neighbor] + backward_explored[neighbor][::-1][1:], 
                    len(forward_explored) + len(backward_explored)                                         
        if backward_queue:
            b_node, b_path = backward_queue.popleft()
            for neighbor in graph[b_node]:
                if neighbor not in backward_explored:
                    backward_explored[neighbor] = b_path + [neighbor]
                    backward_queue.append((neighbor, b_path + [neighbor]))
                    if neighbor in forward_explored:
                        return forward_explored[neighbor] + backward_explored[neighbor][::-1][1:], 
                    len(forward_explored) + len(backward_explored)
    return None, len(forward_explored) + len(backward_explored)

def compare_algorithms():
    G, graph = generate_graph()
    start, goal = 'S', 'G'
    heuristic = {'A': 10, 'B': 11, 'C': 4, 'D': 2, 'E': 4, 'F': 1, 'G': 0,'S': 17}
    algorithms = {
        'BFS': bfs,
        'DFS': dfs,
        'UCS': uniform_cost_search,
        'Best-First': lambda g, s, t: best_first_search(g, s, t, heuristic),
        'A*': lambda g, s, t: a_star_search(g, s, t, heuristic),
        'Bidirectional BFS': bidirectional_bfs
    }
    results = {}
    paths = {}
    for name, algo in algorithms.items():
        start_time = time.time()
        path, explored = algo(graph, start, goal)
        end_time = time.time()
        results[name] = {'Path': path, 'Nodes Explored': explored, 'Time Taken': end_time - start_time}
        paths[name] = path
    for algo, res in results.items():
        print(f"{algo}: Path={res['Path']}, Nodes Explored={res['Nodes Explored']}, Time={res['Time Taken']:.6f}s")
    labels = list(results.keys())
    explored_nodes = [res['Nodes Explored'] for res in results.values()]
    times = [res['Time Taken'] for res in results.values()]
    fig, ax1 = plt.subplots()
    ax2 = ax1.twinx()
    ax1.bar(labels, explored_nodes, color='b', alpha=0.6, label='Nodes Explored')
    ax2.plot(labels, times, color='r', marker='o', label='Time Taken')
    ax1.set_ylabel('Nodes Explored')
    ax2.set_ylabel('Time Taken (s)')
    ax1.set_xlabel('Algorithm')
    fig.legend()
    plt.title('Algorithm Performance Comparison')
    plt.show()
    fig, axes = plt.subplots(1, len(paths), figsize=(20, 4))
    for idx, (name, path) in enumerate(paths.items()):
        ax = axes[idx]
        pos = nx.spring_layout(G)
        nx.draw(G, pos, ax=ax, with_labels=True, node_color='lightgray')
        if path:
            path_edges = list(zip(path, path[1:]))
            nx.draw_networkx_edges(G, pos, edgelist=path_edges, ax=ax, edge_color='r', width=2)
        ax.set_title(name)
    plt.show()
    
compare_algorithms()
