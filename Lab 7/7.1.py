import networkx as nx
import matplotlib.pyplot as plt
from collections import deque

class CityMap:
    def __init__(self, graph):
        self.graph = graph

    def bidirectional_bfs(self, start, goal):
        if start == goal:
            return [start]

        front_visited = {start: None}  
        back_visited = {goal: None} 

        front_queue = deque([start])
        back_queue = deque([goal])

        while front_queue and back_queue:
            
            if front_queue:
                current = front_queue.popleft()
                for neighbor in self.graph[current]:
                    if neighbor not in front_visited:
                        front_visited[neighbor] = current
                        front_queue.append(neighbor)
                        if neighbor in back_visited:
                            return self.construct_path(neighbor, front_visited, back_visited)

            if back_queue:
                current = back_queue.popleft()
                for neighbor in self.graph[current]:
                    if neighbor not in back_visited:
                        back_visited[neighbor] = current
                        back_queue.append(neighbor)
                        if neighbor in front_visited:
                            return self.construct_path(neighbor, front_visited, back_visited)

        return None
    
    def bidirectional_dfs(self, start, goal):
        if start == goal:
            return [start]

        front_visited = {start: None}  
        back_visited = {goal: None} 

        front_stack = [start]
        back_stack = [goal]

        while front_stack and back_stack:
            if front_stack:
                current = front_stack.pop()
                for neighbor in self.graph[current]:
                    if neighbor not in front_visited:
                        front_visited[neighbor] = current
                        front_stack.append(neighbor)
                        if neighbor in back_visited:
                            return self.construct_path(neighbor, front_visited, back_visited)

            if back_stack:
                current = back_stack.pop()
                for neighbor in self.graph[current]:
                    if neighbor not in back_visited:
                        back_visited[neighbor] = current
                        back_stack.append(neighbor)
                        if neighbor in front_visited:
                            return self.construct_path(neighbor, front_visited, back_visited)

        return None

    def construct_path(self, meeting_point, front_visited, back_visited):
        path = []

        current = meeting_point
        while current is not None:
            path.append(current)
            current = front_visited[current]
        path.reverse()

        current = back_visited[meeting_point]
        while current is not None:
            path.append(current)
            current = back_visited[current]

        return path

    def bfs(self, start, goal):
        visited = {start: None}
        queue = deque([start])

        while queue:
            current = queue.popleft()
            if current == goal:
                return self.reconstruct_path(visited, start, goal)

            for neighbor in self.graph[current]:
                if neighbor not in visited:
                    visited[neighbor] = current
                    queue.append(neighbor)

        return None

    def dfs(self, start, goal):
        visited = {}
        stack = [(start, None)]

        while stack:
            current, parent = stack.pop()
            if current not in visited:
                visited[current] = parent
                if current == goal:
                    return self.reconstruct_path(visited, start, goal)

                for neighbor in self.graph[current]:
                    stack.append((neighbor, current))

        return None

    def reconstruct_path(self, visited, start, goal):
        path = []
        current = goal

        while current is not None:
            path.append(current)
            current = visited[current]
        path.reverse()

        return path

    def visualize(self, path1=None, path2=None):
        fig, axes = plt.subplots(1, 2, figsize=(12, 6))
        G = nx.Graph()
        for node, neighbors in self.graph.items():
            for neighbor in neighbors:
                G.add_edge(node, neighbor)

        pos = nx.spring_layout(G)
        
        for ax, path, title in zip(axes, [path1, path2], ["BFS Path", "DFS Path"]):
            nx.draw(G, pos, ax=ax, with_labels=True, node_color="lightblue", edge_color="gray", node_size=500)
            if path:
                path_edges = [(path[i], path[i + 1]) for i in range(len(path) - 1)]
                nx.draw_networkx_edges(G, pos, ax=ax, edgelist=path_edges, edge_color="red", width=2)
            ax.set_title(title)

        plt.show()

if __name__ == "__main__":
    city_graph =  {
    'A': ['B', 'C', 'D'],
    'B': ['A', 'E', 'F'],
    'C': ['A', 'G', 'H'],
    'D': ['A', 'I', 'J'],
    'E': ['B', 'K', 'L'],
    'F': ['B', 'M', 'N'],
    'G': ['C', 'O', 'P'],
    'H': ['C', 'Q', 'R'],
    'I': ['D', 'S', 'T'],
    'J': ['D', 'U', 'V'],
    'K': ['E', 'W'],
    'L': ['E', 'Z1'],
    'M': ['F', 'Z2'],
    'N': ['F', 'Z3'],
    'O': ['G', 'Z4'],
    'P': ['G', 'Z5'],
    'Q': ['H', 'Z6'],
    'R': ['H', 'Z7'],
    'S': ['I', 'Z8'],
    'T': ['I', 'Z9'],
    'U': ['J', 'Z10'],
    'V': ['J', 'Z11'],
    'W': ['K', 'X'],
    'Z1': ['L', 'Y'],
    'Z2': ['M', 'Y'],
    'Z3': ['N', 'Y'],
    'Z4': ['O', 'Y'],
    'Z5': ['P', 'Y'],
    'Z6': ['Q', 'Y'],
    'Z7': ['R', 'Y'],
    'Z8': ['S', 'Y'],
    'Z9': ['T', 'Y'],
    'Z10': ['U', 'Y'],
    'Z11': ['V', 'Y'],
    'X': ['W', 'Y'],
    'Y': ['Z1', 'Z2', 'Z3', 'Z4', 'Z5', 'Z6', 'Z7', 'Z8', 'Z9', 'Z10', 'Z11', 'X', 'Z'],
    'Z': ['Y']
    }
    
    
    city_map = CityMap(city_graph)

    start, goal = 'A', 'Z'
    bidirectional_path = city_map.bidirectional_bfs(start, goal)
    bidirectional_path2 = city_map.bidirectional_dfs(start, goal)
    bfs_path = city_map.bfs(start, goal)
    dfs_path = city_map.dfs(start, goal)

    print("Bidirectional BFS Path:", bidirectional_path)
    print("Standard BFS Path:", bfs_path)
    print("DFS Path:", dfs_path)
    print("Bidirectional DFS Path:", bidirectional_path2)
    city_map.visualize(bfs_path, dfs_path)