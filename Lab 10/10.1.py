import heapq
import numpy as np
class Puzzle:
    def __init__(self, state, parent=None, move=None, depth=0, cost=0):
        self.state = state
        self.parent = parent
        self.move = move
        self.depth = depth
        self.cost = cost
    def __lt__(self, other):
        return self.cost < other.cost
    def get_blank_position(self): 
        return np.where(self.state == 0)
    def generate_children(self):
        children = []
        x, y = self.get_blank_position()
        x, y = x[0], y[0]
        moves = [(x-1, y, 'Up'), (x+1, y, 'Down'), (x, y-1, 'Left'), (x, y+1, 'Right')]
        for new_x, new_y, move in moves:
            if 0 <= new_x < 3 and 0 <= new_y < 3:
                new_state = self.state.copy()
                new_state[x, y], new_state[new_x, new_y] = new_state[new_x, new_y], new_state[x, y]
                children.append(Puzzle(new_state, self, move, self.depth + 1))
        return children
def misplaced_tiles(state, goal):
    return np.sum(state != goal) - 1  
def manhattan_distance(state, goal):
    distance = 0
    for value in range(1, 9):
        x1, y1 = np.where(state == value)
        x2, y2 = np.where(goal == value)
        distance += abs(x1 - x2) + abs(y1 - y2)
    return distance[0]
def a_star(start, goal, heuristic):
    open_list = []
    closed_set = set()
    heapq.heappush(open_list, (0, start))
    explored_nodes = 0
    while open_list:
        _, current = heapq.heappop(open_list)
        explored_nodes += 1
        if np.array_equal(current.state, goal):
            return current, explored_nodes
        closed_set.add(tuple(map(tuple, current.state)))
        for child in current.generate_children():
            if tuple(map(tuple, child.state)) in closed_set:
                continue
            child.cost = child.depth + heuristic(child.state, goal)
            heapq.heappush(open_list, (child.cost, child))
    return None, explored_nodes
def get_solution_path(puzzle):
    path = []
    while puzzle:
        if puzzle.move:
            path.append(puzzle.move)  
        puzzle = puzzle.parent
    return path[::-1]
if __name__ == "__main__":
    start_state = np.array([[1, 2, 3], [8, 0, 4], [7, 6, 5]])
    goal_state = np.array([[2, 8, 1], [0, 4, 3], [7, 6, 5]])
    solution_h1, nodes_h1 = a_star(Puzzle(start_state), goal_state, misplaced_tiles)
    solution_h2, nodes_h2 = a_star(Puzzle(start_state), goal_state, manhattan_distance)
    print("Using H1 (Misplaced Tiles):")
    print("Solution Path:", get_solution_path(solution_h1))
    print("Nodes Explored:", nodes_h1)
    print("Solution Depth:", solution_h1.depth)
    print("\nUsing H2 (Manhattan Distance):")
    print("Solution Path:", get_solution_path(solution_h2))
    print("Nodes Explored:", nodes_h2)
    print("Solution Depth:", solution_h2.depth)
