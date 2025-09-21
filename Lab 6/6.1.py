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

    def visualize(self, path=None):
        G = nx.Graph()
        for node, neighbors in self.graph.items():
            for neighbor in neighbors:
                G.add_edge(node, neighbor)
        pos = nx.spring_layout(G)
        nx.draw(G, pos, with_labels=True, node_color="lightblue", edge_color="gray", node_size=500)
        if path:
            path_edges = [(path[i], path[i + 1]) for i in range(len(path) - 1)]
            nx.draw_networkx_edges(G, pos, edgelist=path_edges, edge_color="red", width=2)
        plt.show()

if __name__ == "__main__":
    city_graph = {
        'A': ['B', 'C'],
        'B': ['A', 'D'],
        'C': ['A', 'D', 'G'],
        'D': ['B', 'C', 'E'],
        'E': ['D', 'F'],
        'F': ['E', 'G'],
        'G': ['C', 'F'],
    }
    city_map = CityMap(city_graph)
    start, goal = 'A', 'G'
    bidirectional_path = city_map.bidirectional_bfs(start, goal)
    bfs_path = city_map.bfs(start, goal)
    dfs_path = city_map.dfs(start, goal)
    print("Bidirectional BFS Path:", bidirectional_path)
    print("Standard BFS Path:", bfs_path)
    print("DFS Path:", dfs_path)
    city_map.visualize(bidirectional_path)