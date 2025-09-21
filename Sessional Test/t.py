import heapq

def greedy_best_first_search(graph,heuristics,start,goal):
    priority_queue=[]
    heapq.heappush(priority_queue,(heuristics[start],start))
    visited= set()
    parent= {start: None}
    while priority_queue:
        _,current= heapq.heappop(priority_queue)
        if current in visited:
            continue
        visited.add(current)
        if current==goal: 
            path=[]
            while current:
                path.append(current)
                current= parent[current]
            return path[::-1]
        for neighbor,_  in graph.get(current,[]):
            if neighbor not in visited:
                heapq.heappush(priority_queue, (heuristics[neighbor], neighbor))
                parent[neighbor] = current
    return None  

graph = {
    'a': [('b', 5), ('c', 4)],
    'b': [('d', 5), ('c', 1)],
    'c': [('e', 10)],
    'd': [('e', 2), ('z', 6)],
    'e': [('z', 5)],
}
heuristics = {
    'a': 11, 'b': 8, 'c': 8, 'd': 4, 'e': 2, 'z': 0
}
path=greedy_best_first_search(graph,heuristics,'a','z')
print("Path found:", path)